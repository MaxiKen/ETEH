"""Week 2 INTERACTIVE blocks: one tailored live demo per topic (tutor-only).

Each entry adds live=[LV(...)] to a topic: a small grid of blue input cells, red cells to correct, orange typed values,
green live formulas, dropdowns and conditional formats, plus numbered steps (do -> the class sees).
Numbers quoted in the steps are computed here from the same rows the topic shows, so the text agrees with the cells."""
import pandas as pd

from ikit import BAR, C, H, HL, IN, L, LV, N, OUT, TY, n0, ng
from w2 import MODULES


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


# ============================================================================================================== 2.1
def _field(cell, n, delim='","'):
    """Excel 2021-safe 'n-th field of a delimited line' (no TEXTSPLIT)."""
    return f'TRIM(MID(SUBSTITUTE({cell},{delim},REPT(" ",300)),({n}-1)*300+1,300))'


_src = [("Last month's till export from the POS system", "CSV file"), ("Today's exchange rates on the CBN website", "Web page"),
        ("Patient admissions in the hospital's records system", "Database"), ("A supplier's price list sent as a PDF", "PDF"),
        ("The finance team's budget workbook on the shared drive", "Another workbook"), ("Numbers you type into this sheet now", "Not external")]
_kinds = ["CSV file", "Web page", "Database", "PDF", "Another workbook", "Not external"]
_g211 = [[H("Where does this data live?", span=4), None, None, None, H("Class answer", span=2), None, H("Check")]]
for i, (q, a) in enumerate(_src, 2):
    _g211.append([C(q, span=4), None, None, None, IN(None, span=2), None, CHK(tick(f"@F{i}", a).replace("✘ think again", f"✘ {a}"))])
_g211.append([SP("Class score"), None, None, None, OUT(f'=COUNTIF(@H2:@H{len(_src) + 1},"✔*")&" / {len(_src)}"', ans=f"0 / {len(_src)}")])
I["2.1.1"] = [LV("Where does it live? Name the source", _g211, [
    ("Read each line. The class picks the source type in column F", "A tick, or the right source"),
    ("Ask: 'Which of these could change tomorrow without you touching Excel?'", "All except the last: that is why external data is connected with Get Data and refreshed, not copied"),
    ("Point at the last line", "Typed data is internal: no source to refresh, and no record of where it came from"),
], reset=f"Reset: select @F2:@F{len(_src) + 1} and press Delete", dv=[(f"@F2:@F{len(_src) + 1}", _kinds)],
    cf=[(f"@H2:@H{len(_src) + 1}", '=LEFT(@H2,1)="✔"', "good"), (f"@H2:@H{len(_src) + 1}", '=LEFT(@H2,1)="✘"', "bad")])]

_fmt = ["xlsx", "xls", "csv", "txt", "json", "pdf"]
_keep = {"Formulas": ["Yes", "Yes", "No", "No", "No", "No"], "Formatting": ["Yes", "Yes", "No", "No", "No", "No"],
         "Many sheets": ["Yes", "Yes", "No", "No", "No", "No"], "Easy to import as a table": ["Yes", "Yes", "Yes", "Yes", "No", "No"]}
_g212 = [[SP("File format"), None, None, None, IN("csv")], [None],
         [H("Does it keep…", span=4), None, None, None, H("Class says"), H("Truth"), H("Check")]]
for i, (feat, ans) in enumerate(_keep.items(), 4):
    arr = "{" + ",".join(f'"{a}"' for a in ans) + "}"
    _g212.append([C(feat, span=4), None, None, None, IN(None),
                  OUT(f'=IF(@F{i}="","?",INDEX({arr},MATCH(@F1,{{"xlsx","xls","csv","txt","json","pdf"}},0)))', ans="?"),
                  CHK(f'=IF(@F{i}="","",IF(@F{i}=@G{i},"✔","✘"))')])
I["2.1.2"] = [LV("Pick a format: what survives the trip?", _g212, [
    ("@F1 is csv. For each row the class says Yes or No in column F", "The truth appears as soon as they answer: CSV keeps values only"),
    ("Clear column F, pick xlsx and ask again", "Formulas, formatting and many sheets all survive"),
    ("Pick json, then pdf", "JSON is nested (records inside records); PDF is a printed page. Both need Power Query to become a table"),
    ("Ask: 'A supplier asks which format to send. What do you say?'", "CSV or xlsx: both load straight into a table"),
], reset="Reset: csv in @F1; select @F4:@F7 and press Delete", dv=[("@F1", _fmt), ("@F4:@F7", ["Yes", "No"])],
    cf=[("@H4:@H7", '=@H4="✔"', "good"), ("@H4:@H7", '=@H4="✘"', "bad")])]

d = B("2.1.3")
I["2.1.3"] = [LV("Import check: did everything arrive?", [
    [H("Fingerprint", span=3), None, None, H("Source (tBookings)"), H("Your import"), H("Check", span=2)],
    [C("Rows", span=3), None, None, OUT("=ROWS(tBookings[BookingID])", "int"), IN(None, "int"),
     CHK('=IF(@F2="","",IF(@F2=@E2,"✔","✘ rows lost"))')],
    [C("Total of Rate", span=3), None, None, OUT("=SUM(tBookings[Rate])", "naira"), IN(None, "naira"),
     CHK('=IF(@F3="","",IF(@F3=@E3,"✔","✘ values changed"))')],
    [C("First CheckIn is a real date?", span=3), None, None, OUT("=ISNUMBER(INDEX(tBookings[CheckIn],1))"), IN(None),
     CHK('=IF(@F4="","",IF(ISNUMBER(@F4),"✔ a date (number underneath)","✘ text: dates will not sort or group"))')],
], [
    ("Do the PRACTICAL import of hotel_bookings.xlsx onto a new sheet", "A green query table with 25 bookings"),
    ("On the new sheet click any cell in the table, look at the status bar (Count) or press Ctrl+Down. Type the row count in @F2",
     f"{len(d)}: ✔"),
    ("Select the imported Rate column; read Sum on the status bar; type it in @F3", f"{ng(d.Rate.sum())}: ✔"),
    ("In @F4 type = then click the first CheckIn cell on the new sheet, Enter", "✔ a date: the workbook import kept real dates"),
    ("Ask: 'Why check at all?'", "Imports can drop rows, round numbers or turn dates into text. Three numbers prove it arrived whole"),
], reset="Reset: delete @F2:@F4 first (the import sheet is about to go), then delete the import sheet and its query",
    cf=[("@G2:@G4", '=LEFT(@G2,1)="✔"', "good"), ("@G2:@G4", '=LEFT(@G2,1)="✘"', "bad")])]

d = B("2.1.4")
_col = "{orders.csv:}"
_hd = d.iloc[0, 0].split(",")
_g214 = [[SP("Line of the file to read (2 = first order)"), None, None, None, IN(2, "int")],
         [SP("Delimiter Excel uses"), None, None, None, IN(",")],
         [SP("The line as raw text"), None, None, None, OUT(f"=INDEX({_col},@F1)", span=4)],
         [SP("Fields found"), None, None, None, OUT('=LEN(@F3)-LEN(SUBSTITUTE(@F3,@F2,""))+1', "int")],
         [None],
         [H(h) for h in _hd]]
_g214.append([OUT(f'=IF(@F4<{i},"",{_field("@F3", i, "@F2")})') for i in range(1, len(_hd) + 1)])
I["2.1.4"] = [LV("Be the CSV parser", _g214, [
    ("Read @F3:@F4 and the row of fields", f"The commas cut line 2 into {len(_hd)} fields: exactly what From Text/CSV does"),
    ("Change @F1 to 6, then 11", "Each line becomes one row of the table"),
    ("Change @F2 to ; (semicolon)", "Fields found: 1. Everything lands in the first column: the classic 'all in column A' import"),
    ("Change @F2 back to a comma. Change @F1 to 1", "The header line: these become the column names"),
], reset="Reset: 2 in @F1 and a comma in @F2", dv=[("@F2", [",", ";", "|"])],
    cf=[("@F4", f"=@F4<>{len(_hd)}", "bad"), ("@F4", f"=@F4={len(_hd)}", "good")])]

d = B("2.1.5")
_col5 = "{admissions.txt:}"
_cands = [("Comma ,", '","'), ("Semicolon ;", '";"'), ("Pipe |", '"|"'), ("Tab", "CHAR(9)")]
_g215 = [[SP("Check the delimiter on line"), None, None, None, IN(5, "int")],
         [None],
         [H("Candidate", span=2), None, H("In the header line"), H("In that line"), H("Verdict", span=3)]]
for i, (lab, ch) in enumerate(_cands, 4):
    _g215.append([C(lab, span=2), None,
                  OUT(f'=LEN(INDEX({_col5},1))-LEN(SUBSTITUTE(INDEX({_col5},1),{ch},""))', "int"),
                  OUT(f'=LEN(INDEX({_col5},@F1))-LEN(SUBSTITUTE(INDEX({_col5},@F1),{ch},""))', "int"),
                  OUT(f'=IF(AND(@D{i}>0,@D{i}=@E{i}),"✔ the delimiter: same count on every line",IF(@D{i}+@E{i}=0,"not used","✘ uneven: part of the data"))', span=3)])
I["2.1.5"] = [LV("Delimiter detective", _g215, [
    ("Read the table", f"Pipes: {d.iloc[0, 0].count('|')} in the header and the same in line 5. A delimiter appears the same number of times on every line"),
    ("Change @F1 to other lines", "The pipe count never changes. Commas, semicolons and tabs: not used"),
    ("Do the PRACTICAL: From Text/CSV > admissions.txt", "If Excel guesses comma, choose Delimiter --Custom-- and type |"),
    ("Ask: 'Why do hospitals and banks like pipes?'", "Names and addresses often contain commas; a pipe almost never appears in real text"),
], reset="Reset: 5 in @F1",
    cf=[("@F4:@F7", '=LEFT(@F4,1)="✔"', "good"), ("@F4:@F7", '=LEFT(@F4,1)="✘"', "bad")])]

d = B("2.1.6")
_c6 = "{customers.csv:}"
_q1 = 'FIND(CHAR(34),@F2)'
_q2 = 'FIND(CHAR(34),@F2,FIND(CHAR(34),@F2)+1)'
_inside = f'MID(@F2,{_q1},{_q2}-{_q1}+1)'
I["2.1.6"] = [LV("Commas inside quotes: naive split vs text qualifier", [
    [SP("Customer line (2 = first customer)"), None, None, None, IN(2, "int")],
    [SP("The raw line"), None, None, None, OUT(f"=INDEX({_c6},@F1)", span=4)],
    [None],
    [SP("Fields if every comma splits (no qualifier)"), None, None, None, OUT('=LEN(@F2)-LEN(SUBSTITUTE(@F2,",",""))+1', "int")],
    [SP("Fields if commas inside quotes are kept (qualifier \")"), None, None, None,
     OUT(f'=IFERROR(LEN(SUBSTITUTE(@F2,{_inside},"X"))-LEN(SUBSTITUTE(SUBSTITUTE(@F2,{_inside},"X"),",",""))+1,@F4)', "int")],
    [SP("Header has"), None, None, None, OUT('=LEN(INDEX(%s,1))-LEN(SUBSTITUTE(INDEX(%s,1),",",""))+1' % (_c6, _c6), "int")],
    [SP("Address field, naive split (field 3)"), None, None, None, OUT(f"={_field('@F2', 3)}", span=3)],
    [SP("Address field, with the qualifier"), None, None, None, OUT(f'=IFERROR(SUBSTITUTE({_inside},CHAR(34),""),"")', span=3)],
], [
    ("Read @F4:@F6", "Naive split: 6 fields, but the header has 5. The comma inside the address cut it in two"),
    ("Point at @F7 and @F8", f"Naive: {d.iloc[1, 0].split(',')[2]} (half an address). With the qualifier: the whole address"),
    ("Change @F1 to 5 and 9", "Every address has a comma, so every line would shift one column to the right"),
    ("Do the PRACTICAL import of customers.csv", "Power Query honours the quotes: 5 columns, each address in one cell"),
], reset="Reset: 2 in @F1",
    cf=[("@F4", "=@F4<>@F6", "bad"), ("@F5", "=@F5=@F6", "good")])]

d = B("2.1.7")
_c7 = "{customers_bank.csv:}"
_ln = f"INDEX({_c7},MATCH(@F1&\"*\",{_c7},0))"
_names7 = [ln.split(",")[0] for ln in d.iloc[1:, 0]]
_fld7 = lambda n: _field(_ln, n)
_dbl = '@F2="Double-click the CSV"'
_us = '@F3="US (mm/dd)"'
I["2.1.7"] = [LV("Damage report: how did the file open?", [
    [SP("Customer"), None, None, None, IN("Tunde Ojo", span=2)],
    [SP("How the file was opened"), None, None, None, IN("Double-click the CSV", span=2)],
    [SP("Laptop date setting"), None, None, None, IN("US (mm/dd)", span=2)],
    [None],
    [H("Field", span=2), None, H("In the file (text)", span=2), None, H("What Excel shows", span=2), None, H("Intact?")],
    [C("Phone", span=2), None, OUT(f"={_fld7(2)}", span=2), None,
     OUT(f'=IF({_dbl},TEXT(VALUE(@D6),"0"),@D6)', span=2), None, CHK('=IF(@D6=@F6,"✔","✘ leading 0 lost")')],
    [C("AccountNo", span=2), None, OUT(f"={_fld7(3)}", span=2), None,
     OUT(f'=IF({_dbl},TEXT(VALUE(@D7),"0"),@D7)', span=2), None, CHK('=IF(@D7=@F7,"✔","✘ digits lost")')],
    [C("OpenedOn (dd/mm/yyyy)", span=2), None, OUT(f"={_fld7(4)}", span=2), None,
     OUT(f'=IF(AND({_dbl},{_us}),IF(VALUE(LEFT(@D8,2))>12,"stays as text: "&@D8,TEXT(DATE(RIGHT(@D8,4),LEFT(@D8,2),MID(@D8,4,2)),"d mmm yyyy")),TEXT(DATE(RIGHT(@D8,4),MID(@D8,4,2),LEFT(@D8,2)),"d mmm yyyy"))', span=2),
     None, CHK(f'=IF(ISNUMBER(SEARCH("text",@F8)),"✘ not a date",IF(AND({_dbl},{_us}),"✘ wrong date","✔"))')],
], [
    ("Read the damage for Tunde Ojo", "Phone loses its 0, the account number 0001234567 becomes 1234567, and 30/06/2025 cannot be read the US way"),
    ("Pick Adaeze Okafor", "03/04/2025 opens as 4 Mar 2025: a wrong date with no warning, which is worse than an error"),
    ("Change @F2 to Get Data (types set to Text / Date with locale)", "All ✔: Power Query lets you choose the type before Excel guesses"),
    ("Do the PRACTICAL: the wrong way first, then the right way", "The same damage, and then the same fix, on the real file"),
], reset="Reset: Tunde Ojo, Double-click the CSV, US (mm/dd)",
    dv=[("@F1", _names7), ("@F2", ["Double-click the CSV", "Get Data (types set to Text / Date with locale)"]), ("@F3", ["US (mm/dd)", "Nigeria / UK (dd/mm)"])],
    cf=[("@H6:@H8", '=LEFT(@H6,1)="✔"', "good"), ("@H6:@H8", '=LEFT(@H6,1)="✘"', "bad")])]

d = B("2.1.8")
_c8 = "{eu_prices.csv:}"
_l8 = f"INDEX({_c8},@F1)"
I["2.1.8"] = [LV("Decimal comma and garbled symbols", [
    [SP("Price line (2 = first product)"), None, None, None, IN(2, "int")],
    [SP("Price as written in the file"), None, None, None, OUT(f"={_field(_l8, 3, chr(34) + ';' + chr(34))}")],
    [SP("Read with English locale (comma = thousands)"), None, None, None, OUT('=VALUE(SUBSTITUTE(@F2,",",""))', "#,##0.00")],
    [SP("Read with German locale (comma = decimal point)"), None, None, None, OUT('=VALUE(SUBSTITUTE(@F2,",","."))', "#,##0.00")],
    [SP("How many times too big?"), None, None, None, OUT("=@F3/@F4", "#,##0")],
    [None],
    [SP("Type text with ₦ or é here"), None, None, None, IN("Rice ₦78,000 at Café Bodija", span=3)],
    [SP("Opened as UTF-8 (right)"), None, None, None, OUT("=@F7", span=3)],
    [SP("Opened as Windows-1252 (wrong)"), None, None, None,
     OUT('=SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(@F7,"₦","â‚¦"),"é","Ã©"),"’","â€™")', span=3)],
], [
    ("Read @F2:@F5", "78000,50 read the English way is 7,800,050: a hundred times too big. Read the German way: 78,000.50"),
    ("Change @F1 to 4 and 9", "Every price with a decimal comma would be wrong, and nothing shows an error"),
    ("Point at @F9", "₦ becomes â‚¦ and é becomes Ã©: the file is UTF-8 but was opened as Windows-1252"),
    ("Type your own name or a price with ₦ in @F7", "The same garbling. Fix: From Text/CSV > File Origin: 65001 Unicode (UTF-8)"),
    ("Do the PRACTICAL: Using Locale… > German (Germany)", "Prices arrive as 78,000.50 etc."),
], reset="Reset: 2 in @F1; type 'Rice ₦78,000 at Café Bodija' in @F7",
    cf=[("@F3", "=@F3<>@F4", "bad"), ("@F4", "=@F3<>@F4", "good"), ("@F9", "=@F9<>@F8", "bad")])]


# ============================================================================================================== 2.2
_raw = {"January": ["  musa BASSEY", "rukayat okafor ", "", "VICTORIA  EKANEM", " chidi nwosu", "Aisha bello  "],
        "February": ["CHIDI NWOSU ", "  victoria ekanem", "musa  bassey", "", "aisha BELLO", "  Rukayat Okafor"]}
_arr = lambda m: "{" + ",".join(f'"{v}"' for v in _raw[m]) + "}"
_g221 = [[SP("Month of the file"), None, None, None, IN("January", span=2)],
         [SP("Step: Trimmed Text (spaces)"), None, None, None, IN("Yes")],
         [SP("Step: Capitalized Each Word"), None, None, None, IN("Yes")],
         [SP("Step: Removed Blank Rows"), None, None, None, IN("Yes")],
         [None],
         [H("Raw file (what arrives)", span=3), None, None, H("After the steps (what loads)", span=3)]]
for i in range(1, 7):
    r = len(_g221) + 1
    _g221.append([C(f'=INDEX(IF(@F1="January",{_arr("January")},{_arr("February")}),{i})', span=3, text=False), None, None,
                  OUT(f'=IF(@B{r}="",IF(@F4="Yes","(row removed)","null"),IF(@F3="Yes",PROPER(IF(@F2="Yes",TRIM(@B{r}),@B{r})),IF(@F2="Yes",TRIM(@B{r}),@B{r})))', span=3)])
_r0 = 7
_g221.append([SP("Rows loaded", 3), None, None, OUT(f'=COUNTIF(@E{_r0}:@E{_r0 + 5},"<>(row removed)")', "int")])
I["2.2.1"] = [LV("Recorded steps replay on next month's file", _g221, [
    ("Read the two columns", "The raw January file is messy; the three steps clean it: spaces gone, names in Proper case, the blank row removed"),
    ("Set @F2 to No", "Extra spaces come back. Each step does one job; switch it off and its job is undone"),
    ("Set @F2 back to Yes. Change @F1 to February", "A new month, a different mess: the SAME steps clean it with no extra work. That is Refresh"),
    ("Ask: 'How many clicks did February cost?'", "None: Power Query replays the recorded steps on whatever file arrives"),
], reset="Reset: January in @F1; Yes in @F2:@F4", dv=[("@F1", ["January", "February"]), ("@F2:@F4", ["Yes", "No"])],
    cf=[(f"@E{_r0}:@E{_r0 + 5}", f'=@E{_r0}="(row removed)"', "pick"), (f"@E{_r0}:@E{_r0 + 5}", f'=@E{_r0}="null"', "bad")])]

I["2.2.2"] = [LV("Clean once, refresh forever: when does it pay off?", [
    [SP("Minutes to clean ONE report by hand"), None, None, None, IN(45, "int")],
    [SP("Reports cleaned each month"), None, None, None, IN(3, "int")],
    [SP("Minutes to BUILD one query (once)"), None, None, None, IN(120, "int")],
    [SP("Minutes to Refresh one query"), None, None, None, IN(2, "int")],
    [None],
    [H("After 12 months", span=4), None, None, None, H("By hand"), H("Power Query")],
    [C("Hours spent", span=4), None, None, None, OUT("=@F1*@F2*12/60", "0.0"), OUT("=(@F3+@F4*12)*@F2/60", "0.0")],
    [C("Hours saved by Power Query", span=4), None, None, None, None, OUT("=@F7-@G7", "0.0")],
    [None],
    [SP("Class guess: in which month does PQ start winning?"), None, None, None, IN(None, "int")],
    [SP("Answer"), None, None, None, OUT('=IF(@F10="","?",IF(@F1<=@F4,"never",INT(@F3/(@F1-@F4))+1))', ans="?"),
     CHK('=IF(OR(@F10="",@F11="never"),"",IF(@F10=@F11,"✔ spot on","✘ off by "&ABS(@F10-@F11)))')],
], [
    ("Ask the class to guess the payback month in @F10", "Month 3: the 2-hour build is paid back after 3 manual cleans"),
    ("Read @F7:@G8", "27 hours by hand against 7.2 with Power Query: about 20 hours saved in one year, for one analyst"),
    ("Change @F1 to 10 (a quick clean)", "PQ still wins, just later (month 16 instead of month 3)"),
    ("Change @F2 to 10 reports", "The saving grows with every report: automation scales, manual work does not"),
], reset="Reset: 45, 3, 120, 2 in @F1:@F4; delete @F10",
    cf=[("@G7", "=@G7<@F7", "good"), ("@G11", '=LEFT(@G11,1)="✔"', "good")])]

_st3 = [("Needs helper columns copied down each month", "Formulas"), ("Every change is listed as a step you can click", "Power Query"),
        ("One Refresh re-runs every cleaning step", "Power Query"), ("The answer updates the instant you type a value", "Formulas"),
        ("The original data is left untouched", "Both"), ("Combines 12 monthly files in one step", "Power Query"),
        ("Edits the source CSV on disk", "Neither")]
_g223 = [[H("Statement", span=4), None, None, None, H("Class says", span=2), None, H("Check")]]
for i, (q, a) in enumerate(_st3, 2):
    _g223.append([C(q, span=4), None, None, None, IN(None, span=2), None, CHK(tick(f"@F{i}", a).replace("think again", a))])
_n3 = len(_st3) + 1
_g223.append([SP("Score"), None, None, None, OUT(f'=COUNTIF(@H2:@H{_n3},"✔*")&" / {len(_st3)}"', ans=f"0 / {len(_st3)}")])
I["2.2.3"] = [LV("Formulas, Power Query, both or neither?", _g223, [
    ("Read each statement; the class votes in column F", "Each answer is checked at once"),
    ("Stop at 'The answer updates the instant you type a value'", "Formulas win here: Power Query waits for Refresh. Neither tool is always better"),
    ("Stop at the last one", "Neither: both read the source and never write back to it"),
], reset=f"Reset: select @F2:@F{_n3} and press Delete", dv=[(f"@F2:@F{_n3}", ["Formulas", "Power Query", "Both", "Neither"])],
    cf=[(f"@H2:@H{_n3}", '=LEFT(@H2,1)="✔"', "good"), (f"@H2:@H{_n3}", '=LEFT(@H2,1)="✘"', "bad")])]

_etl = [("Data > Get Data > From Text/CSV", "Extract"), ("Pick orders.csv in the file dialog", "Extract"),
        ("Remove the blank rows", "Transform"), ("Change OrderDate to type Date", "Transform"),
        ("Split 'Name' into First and Last", "Transform"), ("Close & Load To… > Table", "Load"),
        ("Only Create Connection + Data Model", "Load"), ("From Web > paste the CBN rates URL", "Extract")]
_g224 = [[H("Action", span=4), None, None, None, H("E, T or L?", span=2), None, H("Check")]]
for i, (q, a) in enumerate(_etl, 2):
    _g224.append([C(q, span=4), None, None, None, IN(None, span=2), None, CHK(tick(f"@F{i}", a).replace("think again", a))])
_n4 = len(_etl) + 1
_g224 += [[None], [H("Stage"), H("Actions"), None, None, H("Class got right")]]
for k, st in enumerate(["Extract", "Transform", "Load"]):
    r = _n4 + 3 + k
    _g224.append([C(st), OUT(f'=COUNTIF(@F2:@F{_n4},"{st}")&" placed / {sum(a == st for _, a in _etl)}"'), None, None,
                  OUT(f'=SUMPRODUCT((@F2:@F{_n4}=@B{r})*(LEFT(@H2:@H{_n4},1)="✔"))', "int")])
I["2.2.4"] = [LV("Sort the actions into Extract, Transform, Load", _g224, [
    ("Read each action; the class says Extract, Transform or Load", "Ticks appear; the stage table counts them"),
    ("Ask: 'Which stage holds the most steps in real work?'", "Transform: Extract and Load are a few clicks; cleaning is most of the work"),
    ("Point at 'Only Create Connection'", "Still Load: the destination can be the Data Model instead of a sheet"),
], reset=f"Reset: select @F2:@F{_n4} and press Delete", dv=[(f"@F2:@F{_n4}", ["Extract", "Transform", "Load"])],
    cf=[(f"@H2:@H{_n4}", '=LEFT(@H2,1)="✔"', "good"), (f"@H2:@H{_n4}", '=LEFT(@H2,1)="✘"', "bad")])]

_types = ["Text", "Whole Number", "Decimal Number", "Date", "Date/Time"]
_g225 = [[H("Before you click From Table/Range…", span=4), None, None, None, H("Class predicts", span=2), None, H("Editor shows")],
         [C("How many rows?", span=4), None, None, None, IN(None, "int", span=2), None, OUT('=IF(@F2="","?",ROWS(tPQ))', ans="?")],
         [C("How many columns?", span=4), None, None, None, IN(None, "int", span=2), None, OUT('=IF(@F3="","?",COLUMNS(tPQ))', ans="?")],
         [C("Type icon on Rider", span=4), None, None, None, IN(None, span=2), None, OUT('=IF(@F4="","?","Text")', ans="?")],
         [C("Type icon on Km", span=4), None, None, None, IN(None, span=2), None, OUT('=IF(@F5="","?","Decimal Number")', ans="?")],
         [C("Type icon on PromisedMins", span=4), None, None, None, IN(None, span=2), None, OUT('=IF(@F6="","?","Whole Number")', ans="?")],
         [C("Type icon on Date", span=4), None, None, None, IN(None, span=2), None, OUT('=IF(@F7="","?","Date/Time")', ans="?")],
         [SP("Predictions right"), None, None, None, OUT('=SUMPRODUCT((@F2:@F7<>"")*(@F2:@F7&""=@H2:@H7&""))&" / 6"', ans="0 / 6")]]
I["2.2.5"] = [LV("Predict the editor, then open it", _g225, [
    ("Before clicking anything, the class predicts @F2:@F7", "Column H stays '?' until a prediction is typed"),
    ("Click in tPQ > Data > From Table/Range", "The editor opens; compare the row count (bottom-left) and the type icons (ABC, 123, 1.2, calendar-clock)"),
    ("Look at the Date column", "Date/Time: 01/04/2025 00:00:00. Excel dates arrive with a time. Click the icon > Date to drop it"),
    ("Close the editor: Home > Close & Load ▾ > Close & Load To… > Only Create Connection", "Nothing lands on a sheet. Delete the query afterwards"),
], reset="Reset: select @F2:@F7 and press Delete; delete the tPQ query (Queries & Connections > right-click > Delete)",
    dv=[("@F4:@F7", _types)], cf=[("@H2:@H7", '=AND(@F2<>"",@F2&""=@H2&"")', "good"), ("@H2:@H7", '=AND(@F2<>"",@F2&""<>@H2&"")', "bad")])]

_panes = ["Ribbon", "Queries pane", "Formula bar", "Data preview", "Query Settings"]
_hunt = [("Rename the query", "Query Settings"), ("See the M code of the selected step", "Formula bar"),
         ("Switch between all the queries in the file", "Queries pane"), ("Find Remove Columns and Split Column", "Ribbon"),
         ("Check the column type icons and the first rows", "Data preview"), ("Delete or reorder an Applied Step", "Query Settings")]
_g226 = [[H("Where would you go to…", span=4), None, None, None, H("Class answer", span=2), None, H("Check")]]
for i, (q, a) in enumerate(_hunt, 2):
    _g226.append([C(q, span=4), None, None, None, IN(None, span=2), None, CHK(tick(f"@F{i}", a).replace("think again", a))])
_n6 = len(_hunt) + 1
_g226.append([SP("Found"), None, None, None, OUT(f'=COUNTIF(@H2:@H{_n6},"✔*")&" / {len(_hunt)}"', ans=f"0 / {len(_hunt)}")])
I["2.2.6"] = [LV("Pane hunt: point at it on the screen", _g226, [
    ("Open tPQ in the editor (2.2.5) and project it", "The five areas are visible"),
    ("Read a task; a volunteer points at the area on screen, then the class picks it in column F", "✔ or the right area"),
    ("If the formula bar is missing: View > Formula Bar", "It shows the M code of the current step"),
], reset=f"Reset: select @F2:@F{_n6} and press Delete", dv=[(f"@F2:@F{_n6}", _panes)],
    cf=[(f"@H2:@H{_n6}", '=LEFT(@H2,1)="✔"', "good"), (f"@H2:@H{_n6}", '=LEFT(@H2,1)="✘"', "bad")])]

d = B("2.2.5")
_bad = '@F2="Yes"'
_err = f'AND({_bad},@F4="Yes",@F5="Remove Rating, then filter")'
I["2.2.7"] = [LV("Applied Steps: switch them on, off and reorder", [
    [SP("1. Source (tPQ)"), None, None, None, C("always")],
    [SP("2. Removed Columns: Rating"), None, None, None, IN("Yes")],
    [SP("3. Filtered Rows: Status = Late"), None, None, None, IN("Yes")],
    [SP("4. Filtered Rows: Rating ≥ 4"), None, None, None, IN("No")],
    [SP("Order of steps 2 and 4"), None, None, None, IN("Remove Rating, then filter", span=3)],
    [None],
    [SP("Rows in the preview"), None, None, None,
     OUT(f'=IF({_err},"—",SUMPRODUCT(((tPQ[Status]="Late")+(@F3="No")>0)*((tPQ[Rating]>=4)+(@F4="No")>0)))', "int")],
    [SP("Columns in the preview"), None, None, None, OUT(f'=IF({_err},"—",10-({_bad}))', "int")],
    [SP("Editor message"), None, None, None,
     OUT(f'=IF({_err},"Expression.Error: The column \'Rating\' of the table wasn\'t found.","OK")', span=4)],
], [
    ("Read @F7:@F8", f"{((d.Status == 'Late')).sum()} late deliveries, 9 columns"),
    ("Set @F3 to No (like clicking the X on step 3)", f"All {len(d)} rows come back: deleting a step undoes only that step"),
    ("Set @F3 to Yes and @F4 to Yes", "An error: step 4 needs Rating, but step 2 already removed it"),
    ("Change @F5 to 'Filter, then remove Rating' (drag step 4 above step 2)", f"Fixed: {((d.Status == 'Late') & (d.Rating >= 4)).sum()} rows. Step ORDER matters"),
    ("Do it for real on tPQ in the editor", "The same error appears when a step needs a column an earlier step removed"),
], reset="Reset: Yes, Yes, No in @F2:@F4; 'Remove Rating, then filter' in @F5",
    dv=[("@F2:@F4", ["Yes", "No"]), ("@F5", ["Remove Rating, then filter", "Filter, then remove Rating"])],
    cf=[("@F9", '=@F9<>"OK"', "bad"), ("@F9", '=@F9="OK"', "good")])]

d = B("2.2.8")
_cols8 = [c for c in d.columns if c != "TicketID"]
_cl = "INDEX(tProfile,0,MATCH(@F1,{" + ",".join(f'"{c}"' for c in d.columns) + "},0))"
I["2.2.8"] = [LV("Column quality, live", [
    [SP("Column to profile"), None, None, None, IN("CSAT", span=2)],
    [SP("Class guess: % empty"), None, None, None, IN(None, "pct")],
    [None],
    [H("Profile", span=4), None, None, None, H("Count"), H("Share")],
    [C("Type Power Query would give it", span=4), None, None, None, OUT(f'=IF(COUNT({_cl})>0,"Number","Text")', span=2)],
    [C("Valid", span=4), None, None, None, OUT("=ROWS(tProfile[TicketID])-@F7-@F8", "int"), OUT("=@F6/ROWS(tProfile[TicketID])", "pct")],
    [C("Empty", span=4), None, None, None, OUT(f"=COUNTBLANK({_cl})", "int"),
     OUT('=IF(@F2="","?",@F7/ROWS(tProfile[TicketID]))', "pct", ans="?")],
    [C("Error (text in a number column)", span=4), None, None, None,
     OUT(f'=IF(@F5="Number",COUNTA({_cl})-COUNT({_cl}),0)', "int"), OUT("=@F8/ROWS(tProfile[TicketID])", "pct")],
    [C("Distinct values", span=4), None, None, None, OUT(f'=SUMPRODUCT(({_cl}<>"")/(COUNTIF({_cl},{_cl})+({_cl}="")))', "int")],
    [C("Unique (appear once)", span=4), None, None, None, OUT(f'=SUMPRODUCT(({_cl}<>"")*(COUNTIF({_cl},{_cl})=1))', "int")],
], [
    ("The class guesses the % empty for CSAT in @F2", f"{d.CSAT.isna().mean():.0%} empty: unresolved tickets have no score (shown in Power Query as 80% valid, 20% empty)"),
    ("Change @F1 to Category", f"100% valid, {d.Category.nunique()} distinct, 0 unique: a clean label column"),
    ("Change @F1 to HoursToResolve. Type n/a in one of its blank cells in tProfile", "Error goes to 1: in Power Query a typed number column turns text into Error (red bar)"),
    ("Press Ctrl+Z. Change @F1 to Opened", "Distinct 40, unique 40: every time stamp is different, as it should be"),
    ("Load tProfile into the editor and turn on View > Column quality / distribution", "The same numbers on the green bars"),
], reset="Reset: CSAT in @F1; delete @F2; undo any edits in tProfile", dv=[("@F1", _cols8)],
    cf=[("@F7", "=@F7>0", "pick"), ("@F8", "=@F8>0", "bad")])]

d = B("2.2.5")
_cities = ["All"] + sorted(d.City.unique())
I["2.2.9"] = [LV("Duplicate or Reference: who follows the change?", [
    [SP("Query A (tPQ): keep City"), None, None, None, IN("All", span=2)],
    [SP("Query A: remove the Rating column?"), None, None, None, IN("No")],
    [None],
    [H("Query", span=2), None, H("How it was made", span=2), None, H("Rows"), H("Columns")],
    [C("Query A", span=2), None, C("the original", span=2), None,
     OUT('=IF(@F1="All",ROWS(tPQ),COUNTIF(tPQ[City],@F1))', "int"), OUT('=10-(@F2="Yes")', "int")],
    [C("Query B", span=2), None, C("Duplicate of A", span=2), None, TY(len(d), "int"), TY(10, "int")],
    [C("Query C", span=2), None, C("Reference to A", span=2), None, OUT("=@F5", "int"), OUT("=@G5", "int")],
], [
    ("Read the table", f"All three queries show {len(d)} rows and 10 columns"),
    ("Change @F1 to Lagos (a new step in Query A)", f"A and C drop to {(d.City == 'Lagos').sum()}; B stays {len(d)}. A Duplicate copied A's steps once and lives its own life"),
    ("Set @F2 to Yes", "C loses the column too: a Reference starts from A's RESULT, so it inherits every later change"),
    ("Ask: 'You need a clean base query and three reports from it. Duplicate or Reference?'", "Reference: fix the base once and every report follows"),
    ("Do it in the editor: right-click tPQ > Duplicate, then > Reference", "Query B's steps are a full copy; Query C's only step is Source = tPQ"),
], reset="Reset: All in @F1; No in @F2", dv=[("@F1", _cities), ("@F2", ["Yes", "No"])],
    cf=[("@F6:@G6", "=@F6<>@F$5", "bad"), ("@F7:@G7", "=@F7=@F$5", "good")])]

_dest = ["Table", "PivotTable Report", "PivotChart", "Only Create Connection"]
_big = "@F3>1048575"
I["2.2.10"] = [LV("Where should the query land?", [
    [SP("Close & Load To…"), None, None, None, IN("Table", span=2)],
    [SP("Add this data to the Data Model?"), None, None, None, IN("No")],
    [SP("Rows the query returns"), None, None, None, IN(3000000, "int")],
    [None],
    [H("Result", span=4), None, None, None, H("", span=3)],
    [C("A new sheet with the rows on it?", span=4), None, None, None, OUT('=IF(@F1="Table","Yes: a green table","No")', span=3)],
    [C("Does it fit?", span=4), None, None, None,
     OUT(f'=IF(AND(@F1="Table",{_big}),"✘ No: a sheet stops at 1,048,576 rows","✔ Yes")', span=3)],
    [C("Listed in Queries & Connections?", span=4), None, None, None, OUT('="✔ Yes, always"', span=3)],
    [C("Relationships and Distinct Count (Week 3)?", span=4), None, None, None,
     OUT('=IF(@F2="Yes","✔ Yes: it is in the Data Model","✘ Not without the Data Model")', span=3)],
], [
    ("Read the result for Table with 3,000,000 rows", "✘: a sheet cannot hold it"),
    ("Change @F1 to Only Create Connection and @F2 to Yes", "No sheet, but all 3 million rows are in the Data Model, ready for a PivotTable"),
    ("Change @F3 to 25 and @F1 to Table", "A small lookup list belongs on a sheet where people can see it"),
    ("Do it on a real query: Queries & Connections > right-click > Load To…", "The same four choices and the Data Model tick box"),
], reset="Reset: Table, No, 3000000 in @F1:@F3", dv=[("@F1", _dest), ("@F2", ["Yes", "No"])],
    cf=[("@F6:@F9", '=LEFT(@F6,1)="✔"', "good"), ("@F6:@F9", '=LEFT(@F6,1)="✘"', "bad")])]


# ============================================================================================================== 2.3
d = B("2.3.1")
I["2.3.1"] = [LV("Table or fixed range: who sees the new patient?", [
    [H("Source the query points at", span=4), None, None, None, H("Rows it brings on Refresh", span=2)],
    [C("A fixed sheet range (typed when the query was made)", span=4), None, None, None, TY(len(d), "int", span=2)],
    [C("The table tPatients", span=4), None, None, None, OUT("=ROWS(tPatients)", "int", span=2)],
    [None],
    [SP("Patients missed by the fixed range"), None, None, None, OUT("=@F3-@F2", "int"),
     CHK('=IF(@F5=0,"✔ both agree","✘ "&@F5&" new patient(s) silently left out")')],
], [
    ("Read @F2:@F3", f"Both bring {len(d)} rows today"),
    (f"Click the empty cell just below the last PatientID ({{PatientID@{len(d)}}}) and type MSH-2021, then Tab across: "
     "2025-01-28, Iroko, 35, Malaria, 4, 150000", "The table stretches to take the new row (its banding continues)"),
    ("Read @F3 and @F5", f"The table query now brings {len(d) + 1}; the fixed range still stops at {len(d)}: ✘ 1 new patient left out"),
    ("Ask: 'Which one would you trust next month?'", "The table: that is why the Navigator's table icon beats the sheet icon"),
    ("Do the PRACTICAL: patients.xlsx shows the sheet Admissions AND the table tPatients", "Pick the table"),
], reset="Reset: select the new row of tPatients > right-click > Delete > Table Rows",
    cf=[("@G5", '=LEFT(@G5,1)="✘"', "bad"), ("@G5", '=LEFT(@G5,1)="✔"', "good")])]

d = B("2.3.2")
_hd2 = d.iloc[0, 0].split(",")
_ty2 = ["Text", "Date/Time", "Text", "Text", "Text", "Whole Number", "Whole Number", "Text"]
_g232 = [[SP("Step 'Promoted Headers' on?"), None, None, None, IN("Yes")],
         [SP("Rows in the preview"), None, None, None, OUT(f'=IF(@F1="Yes",{len(d) - 1},{len(d)})', "int")],
         [None],
         [L("Column name")] + [OUT(f'=IF(@$F$1="Yes","{h}","Column{j}")', wrap=True) for j, h in enumerate(_hd2, 1)],
         [L("Detected type")] + [OUT(f'=IF(@$F$1="Yes","{t}","Text")', wrap=True) for t in _ty2],
         [L("First row")] + [OUT(f'=IF(@$F$1="Yes","{v}","{h}")', wrap=True) for h, v in zip(_hd2, d.iloc[1, 0].split(","))]]
_g232[3][0] = L("Name")
I["2.3.2"] = [LV("What 'Promoted Headers' and 'Changed Type' do", _g232, [
    ("Read the three rows", f"{len(_hd2)} named columns; DateTime is Date/Time, Amount and Fee Whole Number; {len(d) - 1} rows"),
    ("Set @F1 to No (delete the Promoted Headers step)", "Column1…Column8, the header line becomes row 1, and every type falls back to Text: a number column with a word in it is text"),
    ("Set @F1 back to Yes", "Headers return and Changed Type can detect real types again"),
    ("Do the PRACTICAL: momo_week.csv > Transform Data and click each Applied Step", "Source, Promoted Headers, Changed Type: the same three states"),
], reset="Reset: Yes in @F1", dv=[("@F1", ["Yes", "No"])],
    cf=[("@C4:@J6", '=$F$1="No"', "pick")], heights={4: 30, 5: 30, 6: 30})]

d = B("2.3.3")
_c3 = "{abuja_weather.txt:}"
_hd3 = d.iloc[0, 0].split("\t")
_g233 = [[SP("Delimiter you pick"), None, None, None, IN("Comma", span=2)],
         [SP("Character code"), None, None, None, OUT('=IF(@F1="Tab",9,IF(@F1="Comma",44,IF(@F1="Space",32,59)))', "int")],
         [SP("Columns found"), None, None, None, OUT(f'=LEN(INDEX({_c3},1))-LEN(SUBSTITUTE(INDEX({_c3},1),CHAR(@F2),""))+1', "int")],
         [None],
         [H(h) for h in _hd3]]
_r3 = len(_g233) + 1
for i in range(2, len(d) + 1):
    row = []
    for j in range(1, len(_hd3) + 1):
        f = _field(f"INDEX({_c3},{i})", j, "CHAR(@$F$2)")
        row.append(OUT(f'=IF(@$F$3<{j},"",IFERROR(--{f},{f}))' if j > 2 else f'=IF(@$F$3<{j},"",{f})',
                       "pct" if _hd3[j - 1] == "Humidity" else "gen"))
    _g233.append(row)
_r3e = len(_g233)
_g233 += [[None], [SP("Wettest month"), None, None, None,
                   OUT(f'=IF(@F3<3,"— not split yet",INDEX(@C{_r3}:@C{_r3e},MATCH(MAX(@D{_r3}:@D{_r3e}),@D{_r3}:@D{_r3e},0)))')]]
_wet = d.iloc[1:, 0].str.split("\t", expand=True)
_wet = _wet.iloc[_wet[2].astype(float).values.argmax(), 1]
I["2.3.3"] = [LV("Pick the delimiter yourself", _g233, [
    ("Read the grid with Comma picked", "One column only, and the wettest month cannot be found: the file has no commas"),
    ("Change @F1 to Space, then Semicolon", "Still one column"),
    ("Change @F1 to Tab", f"{len(_hd3)} columns, 12 months, numbers as numbers, Humidity as %. Wettest month: {_wet}"),
    ("Do the PRACTICAL: From Text/CSV > abuja_weather.txt", "Delimiter: Tab (pick it in the drop-down if Excel guesses wrong)"),
], reset="Reset: Comma in @F1", dv=[("@F1", ["Comma", "Semicolon", "Space", "Tab"])],
    cf=[("@F3", f"=@F3<>{len(_hd3)}", "bad"), ("@F3", f"=@F3={len(_hd3)}", "good")])]

ja, fe = B("2.3.4", 1), B("2.3.4", 2)
_jh, _fh = "{1:OrderID}{1:h}:{1:Sales}{1:h}", "{2:OrderID}{2:h}:{2:Sales}{2:h}"
I["2.3.4"] = [LV("Append check: do the headers match?", [
    [H("", span=3), None, None, H("tJanA"), H("tFebA"), H("Append1")],
    [C("Rows", span=3), None, None, OUT("=ROWS(tJanA)", "int"), OUT("=ROWS(tFebA)", "int"), OUT("=@E2+@F2", "int")],
    [C("Columns", span=3), None, None, OUT("=COLUMNS(tJanA)", "int"), OUT("=COLUMNS(tFebA)", "int"),
     OUT(f"=@E3+SUMPRODUCT(--(COUNTIF({_jh},{_fh})=0))", "int")],
    [C("Total in the 'Sales' column", span=3), None, None, OUT("=SUM({1:Sales:})", "naira"), OUT("=SUM({2:Sales:})", "naira"),
     OUT(f'=@E4+IF(COUNTIF({_fh},"Sales")>0,@F4,0)', "naira")],
    [None],
    [SP("Verdict", 3), None, None,
     OUT(f'=IF(@G3=@E3,"✔ Clean append: same headers","✘ "&(@G3-@E3)&" extra column(s), February\'s sales sit in a new column with nulls for January")', span=4)],
], [
    ("Read the table", f"{len(ja)} + {len(fe)} = {len(ja) + len(fe)} rows, 6 columns, total ₦{ja.Sales.sum() + fe.Sales.sum():,}"),
    ("Rename the header of tFebA's Sales column ({2:Sales}{2:h}) to Amount", "Append1 gets 7 columns and its Sales total drops to January only: ✘"),
    ("Rename it back to Sales", "✔ Append matches columns by NAME, not by position"),
    ("Do the PRACTICAL: orders_jan_feb.xlsx > both tables > Append Queries as New", f"Append1 with {len(ja) + len(fe)} rows"),
], reset="Reset: the header {2:Sales}{2:h} must say Sales",
    cf=[("@E6", '=LEFT(@E6,1)="✘"', "bad"), ("@E6", '=LEFT(@E6,1)="✔"', "good")])]

import p2 as _p2  # noqa: E402
_na = _p2._newag
_files = []
for k in (1, 2, 3):
    nm = B("2.3.5", k).columns[0]
    _files.append((nm, k))
_g235 = [[H("File in the Agents folder", span=3), None, None, H("In folder?"), H("Rows"), H("Amount", span=2)]]
for i, (nm, k) in enumerate(_files, 2):
    rng = f"{{{k}:{nm}}}{{{k}:2}}:{{{k}:{nm}}}{{{k}:n}}"
    _g235.append([C(nm, span=3), None, None, IN("Yes"), OUT(f'=IF(@E{i}="Yes",ROWS({rng}),0)', "int"),
                  OUT(f'=IF(@E{i}="Yes",SUMPRODUCT(--TRIM(MID(SUBSTITUTE({rng},",",REPT(" ",300)),601,300))),0)', "naira", span=2)])
_ia = len(_g235) + 1
_g235.append([C("aba_rd.csv (waiting in Agents_new)", span=3), None, None, IN("No"),
              OUT(f'=IF(@E{_ia}="Yes",{len(_na)},0)', "int"), OUT(f'=IF(@E{_ia}="Yes",{int(_na.Amount.sum())},0)', "naira", span=2)])
_is = _ia + 1
_g235.append([C("notes.txt (someone's stray file)", span=3), None, None, IN("No"), C("—"), C("—", span=2)])
_g235 += [[None], [SP("Combined query", 3), None, None, OUT(f'=COUNTIF(@E2:@E{_ia},"Yes")&" files"'),
                   OUT(f"=SUM(@F2:@F{_ia})", "int"), OUT("=" + "+".join(f"@G{i}" for i in range(2, _ia + 1)), "naira", span=2)],
          [SP("Refresh result", 3), None, None,
           OUT(f'=IF(@E{_is}="Yes","✘ Error: notes.txt has different columns. Filter Extension = .csv before Combine","✔ Combined")', span=4)]]
_t3 = sum(len(B("2.3.5", k)) - 1 for k in (1, 2, 3))
I["2.3.5"] = [LV("Folder combine: drop files in, refresh", _g235, [
    ("Read the totals", f"3 files, {_t3} rows"),
    (f"Set aba_rd.csv to Yes (copy it into the folder, Refresh All)", f"{_t3 + len(_na)} rows: a new agent arrives with no new steps"),
    ("Set kubwa.csv to No (the file is deleted)", "Its rows vanish on the next Refresh"),
    ("Set notes.txt to Yes", "✘: one odd file breaks the combine. Filter the Extension column to .csv in the query"),
    ("Do the PRACTICAL: From Folder > Agents > Combine & Transform", "The same totals; then copy aba_rd.csv in and Refresh"),
], reset=f"Reset: Yes, Yes, Yes, No, No in @E2:@E{_is}", dv=[(f"@E2:@E{_is}", ["Yes", "No"])],
    cf=[(f"@E{_is + 3}", '=LEFT(@E' + str(_is + 3) + ',1)="✘"', "bad"), (f"@E{_is + 3}", '=LEFT(@E' + str(_is + 3) + ',1)="✔"', "good")])]

_locs = ["C:\\ETEH\\Week2_Data\\momo_week.csv", "C:\\ETEH\\Week2_Data\\moved\\momo_week.csv", "D:\\Shared\\Finance\\momo_week.csv"]
I["2.3.6"] = [LV("The file moved: what breaks and where to fix it", [
    [SP("Where the file is now"), None, None, None, IN(_locs[0], span=4)],
    [SP("Path saved in the query (Data Source Settings)"), None, None, None, IN(_locs[0], span=4)],
    [SP("Queries that read this file"), None, None, None, IN(3, "int")],
    [None],
    [SP("Source step in M"), None, None, None, OUT('="Source = Csv.Document(File.Contents("""&@F2&"""))"', span=4)],
    [SP("Refresh All"), None, None, None,
     OUT('=IF(@F1=@F2,"✔ Loads","✘ DataSource.Error: Could not find file \'"&@F2&"\'")', span=4)],
    [SP("Places to edit: path typed in each query"), None, None, None, OUT('=IF(@F1=@F2,0,@F3)', "int")],
    [SP("Places to edit: Data Source Settings"), None, None, None, OUT('=IF(@F1=@F2,0,1)', "int")],
], [
    ("Read @F5:@F6", "The path is stored inside the query; it loads"),
    ("Change @F1 to the moved folder (you moved the file)", "✘ DataSource.Error: the query still looks in the old place"),
    ("Change @F2 to match @F1 (Data Source Settings > Change Source…)", "✔ Loads again. One change fixes every query that uses that file"),
    ("Change @F3 to 12 and move the file again", "12 queries to fix by hand, or 1 change in Data Source Settings"),
    ("Do the PRACTICAL: move momo_week.csv, Refresh, fix it", "The same error and the same fix, for real"),
], reset=f"Reset: the first path in @F1 and @F2; 3 in @F3", dv=[("@F1:@F2", _locs)],
    cf=[("@F6", '=LEFT(@F6,1)="✘"', "bad"), ("@F6", '=LEFT(@F6,1)="✔"', "good")])]

d = B("2.3.7")
_lj = row_of(d, (d.State == "Lagos") & (d.Month == "Jan"))
I["2.3.7"] = [LV("Stale or fresh? Catch the report before it goes out", [
    [SP("Source now: average price in tSrc"), None, None, None, OUT("=AVERAGE(tSrc[PricePerLitre])", "#,##0.0")],
    [SP("Query output: average of the loaded copy"), None, None, None, IN(None, "#,##0.0")],
    [None],
    [SP("Report status"), None, None, None,
     OUT('=IF(@F2="","",IF(ROUND(@F1-@F2,6)=0,"✔ Fresh: the output matches the source","✘ Stale: the source changed. Press Refresh All"))', span=4)],
], [
    ("Click in tSrc > Data > From Table/Range > Close & Load (a new sheet with a green copy)", "The loaded copy of the 12 prices"),
    ("In @F2 type =AVERAGE( then select the PricePerLitre column of the green copy and press Enter", f"{d.PricePerLitre.mean():,.1f}: ✔ Fresh"),
    (f"Back here, change {d.State[_lj - 1]} {d.Month[_lj - 1]} ({{PricePerLitre@{_lj}}}) from {d.PricePerLitre[_lj - 1]} to 1100",
     "@F1 moves at once; @F2 does not: ✘ Stale. A query is a snapshot until it is refreshed"),
    ("Data > Refresh All", "The green copy updates, @F2 catches up: ✔ Fresh"),
    ("Ask: 'How do you make sure nobody forgets?'", "Query Properties > Refresh data when opening the file"),
], reset=f"Reset: set {{PricePerLitre@{_lj}}} back to {d.PricePerLitre[_lj - 1]}; delete @F2 first, then delete the new sheet and its query",
    cf=[("@F4", '=LEFT(@F4,1)="✘"', "bad"), ("@F4", '=LEFT(@F4,1)="✔"', "good")])]


# ============================================================================================================== 2.4
_st = _p2.STORES
_g241 = [[H("Store"), H("City"), H("FloorSqm"), H("The HTML the web page holds (what From Web reads)", span=5)]]
_g241.append([C(""), C(""), C(""), OUT('="<table>  <tr><th>Store</th><th>City</th><th>FloorSqm</th></tr>"', span=5, wrap=False)])
for i, r in enumerate(_st.head(3).itertuples(), 3):
    _g241.append([IN(r.Store), IN(r.City), IN(int(r.FloorSqm), "int"),
                  OUT(f'=IF(@B{i}="","","  <tr><td>"&@B{i}&"</td><td>"&@C{i}&"</td><td>"&@D{i}&"</td></tr>")', span=5, wrap=False)])
for i in (6, 7):
    _g241.append([IN(None), IN(None), IN(None, "int"),
                  OUT(f'=IF(@B{i}="","","  <tr><td>"&@B{i}&"</td><td>"&@C{i}&"</td><td>"&@D{i}&"</td></tr>")', span=5, wrap=False)])
_g241.append([C(""), C(""), C(""), OUT('="</table>"', span=5, wrap=False)])
_g241 += [[None], [SP("Navigator would show: Table 1 with", 3), None, None, OUT('=COUNTA(@B3:@B7)&" rows, 3 columns"', span=3)]]
I["2.4.1"] = [LV("Type a row, watch the HTML grow", _g241, [
    ("Read the right-hand side", "A web table is text: <tr> is a row, <td> is a cell. Power Query reads those tags into rows and columns"),
    (f"Type a fourth store in @B6:@D6: {_st.Store[3]}, {_st.City[3]}, {int(_st.FloorSqm[3])}", "A new <tr> line, and the Navigator count goes to 4 rows"),
    ("Open store_directory.html in a browser > right-click > View page source", "The same <table>, <tr>, <td> tags, written by a website"),
    ("Do the PRACTICAL: From Web with the file path", f"Table 1 lists the {len(_st)} stores"),
    ("Ask: 'What if the website owner adds a store tomorrow?'", "Refresh: the new <tr> becomes a new row"),
], reset=f"Reset: {_st.Store[0]}, {_st.Store[1]}, {_st.Store[2]} rows stay; delete @B6:@D7")]

d = B("2.4.2")
I["2.4.2"] = [LV("Did the PDF come through as numbers?", [
    [H("Fingerprint", span=3), None, None, H("This block"), H("Your import"), H("Check", span=2)],
    [C("Rows (no title or Total row)", span=3), None, None, OUT("=ROWS({Market:})", "int"), IN(None, "int"),
     CHK('=IF(@F2="","",IF(@F2=@E2,"✔","✘ extra or missing rows"))')],
    [C("Total of Jan", span=3), None, None, OUT("=SUM({Jan:})", "naira"), IN(None, "naira"),
     CHK('=IF(@F3="","",IF(@F3=@E3,"✔",IF(@F3=0,"✘ 0: the months came in as text","✘ values changed")))')],
    [C("First Jan price is a number?", span=3), None, None, OUT("=ISNUMBER({Jan@1})"), IN(None),
     CHK('=IF(@F4="","",IF(ISNUMBER(@F4),"✔ a number","✘ text: set the type to Whole Number"))')],
    [None],
    [SP("A PDF price that arrived as text", 3), None, None, IN("38,000", text=True), L("SUM of it"), OUT("=SUM(@E6)", "naira")],
    [SP("Fixed with a type change (VALUE)", 3), None, None, OUT("=VALUE(@E6)", "naira")],
], [
    ("Do the PRACTICAL import of market_bulletin.pdf onto a new sheet", f"{len(d)} rows, Market to Apr"),
    ("Type the row count in @F2 and the Jan total (status bar Sum) in @F3", f"{len(d)} and ₦{d.Jan.sum():,}: ✔ ✔"),
    ("In @F4 type = and click the first Jan price on the new sheet", "✔ a number: Power Query typed the months as numbers"),
    ("Point at @E6:@G6 and @E7", "When a PDF price arrives as text, SUM ignores it: 0. A type change turns it back into 38,000"),
], reset="Reset: delete @F2:@F4 first, then delete the import sheet and its query; 38,000 stays in @E6",
    cf=[("@G2:@G4", '=LEFT(@G2,1)="✔"', "good"), ("@G2:@G4", '=LEFT(@G2,1)="✘"', "bad"), ("@G6", "=@G6=0", "bad")])]

d = B("2.4.3")
_mo = [c for c in d.columns if c not in ("Market", "Item")]
_moa = "{" + ",".join(f'"{m}"' for m in _mo) + "}"
I["2.4.3"] = [LV("Unpivot, one row at a time", [
    [SP("Wide table (tBul)"), None, None, None, OUT('=ROWS(tBul)&" rows × "&COLUMNS(tBul)&" columns"', span=2)],
    [SP("Month columns being unpivoted"), None, None, None, IN(len(_mo), "int")],
    [SP("Tidy table after Unpivot Other Columns"), None, None, None, OUT('=ROWS(tBul)*@F2&" rows × 4 columns"', span=2)],
    [None],
    [SP("Show tidy row number"), None, None, None, IN(6, "int")],
    [H("Market"), H("Item", span=2), None, H("Month"), H("Price"), H("Came from", span=2)],
    [OUT(f"=INDEX(tBul[Market],INT((@F5-1)/{len(_mo)})+1)"), OUT(f"=INDEX(tBul[Item],INT((@F5-1)/{len(_mo)})+1)", span=2), None,
     OUT(f"=INDEX({_moa},MOD(@F5-1,{len(_mo)})+1)"),
     OUT(f"=INDEX(tBul[[{_mo[0]}]:[{_mo[-1]}]],INT((@F5-1)/{len(_mo)})+1,MOD(@F5-1,{len(_mo)})+1)", "naira"),
     OUT(f'="wide row "&(INT((@F5-1)/{len(_mo)})+1)&", column "&INDEX({_moa},MOD(@F5-1,{len(_mo)})+1)', span=2)],
], [
    ("Read @F1:@F3", f"{len(d)} × {len(d.columns)} wide becomes {len(d) * len(_mo)} × 4 tidy: every price gets its own row"),
    ("Change @F5 to 1, 2, 3, 4, 5", "Rows 1-4 are the same item across the four months; row 5 starts the next item"),
    (f"Change @F5 to {len(d) * len(_mo)}", f"The last price: {d.Item.iloc[-1]} in {_mo[-1]}"),
    ("Ask: 'May's bulletin adds a column. What happens?' Change @F2 to 5", f"{len(d) * 5} tidy rows; Unpivot OTHER Columns picks up May without editing the step"),
    ("Do it in Power Query: tBul > select Market and Item > Unpivot Other Columns", f"{len(d) * len(_mo)} rows: Market, Item, Attribute, Value"),
], reset=f"Reset: {len(_mo)} in @F2; 6 in @F5", cf=[("@B7:@G7", "=TRUE", "pick")])]

s1, s2 = B("2.4.4", 1), B("2.4.4", 2)
_sid, _sam = "{1:TxnID:}", "{1:Amount:}"
_lid = "{2:TxnID}{2:1}:{2:TxnID}{1:n}"
_lam = "{2:Amount}{2:1}:{2:Amount}{1:n}"
_miss = s1[~s1.TxnID.isin(s2.TxnID)].iloc[0]
_m = s1.merge(s2, on="TxnID")
_diff = _m[_m.Amount_x != _m.Amount_y].iloc[0]
_dr = row_of(s2, s2.TxnID == _diff.TxnID)
I["2.4.4"] = [LV("Reconcile, then fix the ledger until the gap is zero", [
    [SP("Statement total (PDF)"), None, None, None, OUT(f"=SUM({_sam})", "naira")],
    [SP("Ledger total"), None, None, None, OUT(f"=SUM({_lam})", "naira")],
    [SP("Gap"), None, None, None, OUT("=@F1-@F2", "naira")],
    [SP("Statement lines missing from the ledger"), None, None, None, OUT(f"=SUMPRODUCT(--(COUNTIF({_lid},{_sid})=0))", "int")],
    [SP("Lines in both, amounts differ"), None, None, None,
     OUT(f"=SUMPRODUCT((COUNTIF({_lid},{_sid})>0)*(SUMIF({_lid},{_sid},{_lam})<>{_sam}))", "int", ans=1)],
    [SP("Status"), None, None, None, OUT('=IF(AND(@F3=0,@F4=0,@F5=0),"✔ Reconciled","✘ Not yet: "&@F4&" missing, "&@F5&" wrong amount")', span=4, ans="✘ Not yet: 1 missing, 1 wrong amount")],
    [None],
    [SP("Look up one TxnID"), None, None, None, IN(_diff.TxnID)],
    [SP("Statement / ledger"), None, None, None, OUT(f'=SUMIF({_sid},@F8,{_sam})', "naira"),
     OUT(f'=IF(COUNTIF({_lid},@F8)=0,"missing",SUMIF({_lid},@F8,{_lam}))', "naira"),
     CHK('=IF(@G9="missing","✘ not in the ledger",IF(@F9=@G9,"✔ agrees","✘ differs by "&TEXT(@G9-@F9,"#,##0")))')],
], [
    ("Read @F1:@F6", f"A gap of ₦{s1.Amount.sum() - s2.Amount.sum():,}: 1 missing line and 1 wrong amount"),
    (f"Point at @F8:@H9 ({_diff.TxnID})", f"Statement ₦{_diff.Amount_x:,}, ledger ₦{_diff.Amount_y:,}: the ledger was keyed twice"),
    (f"Correct the ledger: type {_diff.Amount_x} in {{2:Amount@{_dr}}}", f"Wrong amounts: 0. Gap now ₦{_miss.Amount:,}"),
    (f"Change @F8 to {_miss.TxnID}", "✘ not in the ledger"),
    (f"Add it to the empty ledger row {{2:TxnID}}{{1:n}}: {_miss.TxnID} there and {_miss.Amount} in {{2:Amount}}{{1:n}}", "✔ Reconciled: gap 0"),
], reset=f"Reset: {_diff.Amount_y} back in {{2:Amount@{_dr}}}; clear {{2:TxnID}}{{1:n}}:{{2:Amount}}{{1:n}}; {_diff.TxnID} in @F8",
    dv=[("@F8", list(s1.TxnID))],
    cf=[("@F6", '=LEFT(@F6,1)="✔"', "good"), ("@F6", '=LEFT(@F6,1)="✘"', "bad"), ("@H9", '=LEFT(@H9,1)="✘"', "bad"), ("@H9", '=LEFT(@H9,1)="✔"', "good")])]


LIVE = {k: (v if isinstance(v, dict) else dict(live=v)) for k, v in I.items()}
