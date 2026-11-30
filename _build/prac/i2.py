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
    cf=[("@C4:@J6", '=@$F$1="No"', "pick")], heights={4: 30, 5: 30, 6: 30})]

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


# ============================================================================================================== 2.5
d = B("2.5.1")
_cu, _ci = "{Customer:}", "{City:}"
_case = lambda r: (f'SUMPRODUCT(--((ISNUMBER(FIND(LEFT(TRIM({r})&" "),"abcdefghijklmnopqrstuvwxyz"))'
                   f'+ISNUMBER(FIND(MID(TRIM({r})&"  ",2,1),"ABCDEFGHIJKLMNOPQRSTUVWXYZ")))>0))')
_issues = [
    ("Extra spaces (Customer, City)", f"=SUMPRODUCT(--(LEN({_cu})<>LEN(TRIM({_cu}))))+SUMPRODUCT(--(LEN({_ci})<>LEN(TRIM({_ci}))))"),
    ("Inconsistent case (Customer, City)", f"={_case(_cu)}+{_case(_ci)}"),
    ("Duplicate OrderID rows", "=ROUND(ROWS({OrderID:})-SUMPRODUCT(1/COUNTIF({OrderID:},{OrderID:})),0)"),
    ("Amounts stored as text", "=COUNTA({Amount:})-COUNT({Amount:})"),
    ("Missing amounts", "=COUNTBLANK({Amount:})"),
    ("Impossible (negative) amounts", '=COUNTIF({Amount:},"<0")'),
    ("Keying errors (over 10 × the median)", '=COUNTIF({Amount:},">"&10*MEDIAN({Amount:}))'),
    ("Dates stored as text", "=COUNTA({OrderDate:})-COUNT({OrderDate:})"),
    ("Placeholders ('N/A')", '=COUNTIF({Customer:},"N/A")'),
    ("Abbreviations ('Abj', 'Elec')", '=COUNTIF({City:},"Abj")+COUNTIF({Category:},"Elec")'),
]
_g251 = [[H("Problem", span=4), None, None, None, H("Count")]]
for i, (lab, f) in enumerate(_issues, 2):
    _g251.append([C(lab, span=4), None, None, None, OUT(f, "int")])
_n1 = len(_issues) + 1
_g251.append([SP("Problems left"), None, None, None, OUT(f"=SUM(@F2:@F{_n1})", "int"),
              CHK(f'=IF(@F{_n1 + 1}=0,"✔ clean","✘ not ready to analyse")')])
_c0 = d.Customer[0]
I["2.5.1"] = [LV("Dirty-data scoreboard: fix a cell, watch the count fall", _g251, [
    ("Ask the class to find the red cells and name each problem before you show the board", "Then read the board: 18 problems in 10 rows"),
    ("Retype {Amount@2} as 95000 (no apostrophe)", "Amounts stored as text: 2 → 1. The number moves to the right"),
    ("Retype {Customer@1} as Adaeze Okafor", "Extra spaces −1 and Inconsistent case −1"),
    ("Change {Category@5} to Electronics", "Abbreviations 2 → 1. Total 18 → 14"),
    ("Ask: 'How long would the other 14 take by hand on 50,000 rows?'", "That is why the rest of 2.5 (formulas) and 2.6 (Power Query) exist"),
], reset=f"Reset: press Ctrl+Z three times (or retype '95000 with an apostrophe in {{Amount@2}}, "
         f"{len(_c0) - len(_c0.lstrip())} spaces + {_c0.strip()} + {len(_c0) - len(_c0.rstrip())} space in {{Customer@1}}, Elec in {{Category@5}})",
    cf=[(f"@F2:@F{_n1}", "=@F2>0", "bad"), (f"@F2:@F{_n1}", "=@F2=0", "good"),
        (f"@G{_n1 + 1}", f'=LEFT(@G{_n1 + 1},1)="✔"', "good"), (f"@G{_n1 + 1}", f'=LEFT(@G{_n1 + 1},1)="✘"', "bad")])]


def _probquiz(code, items):
    g = [[H("What you see in a file", span=4), None, None, None, H("Which problem?", span=3), None, None, H("Fixed in")]]
    for i, (q, a) in enumerate(items, 2):
        g.append([C(q, span=4), None, None, None, IN(None, span=3), None, None,
                  OUT(f'=IF(@F{i}="","",IF(@F{i}="{a}","✔ "&INDEX({{Topic:}},MATCH(@F{i},{{Problem:}},0)),"✘"))')])
    n = len(items) + 1
    g.append([SP("Score"), None, None, None, OUT(f'=COUNTIF(@I2:@I{n},"✔*")&" / {len(items)}"', ans=f"0 / {len(items)}")])
    return g, n


_q252 = [("ID AP-5007 sits on two rows with identical values", "Duplicate records"),
         ("'Ikeja ' will not match 'Ikeja' in a lookup", "Extra spaces"),
         ("'TBC' typed in the Phone column", "Placeholder values"),
         ("'P/H', 'PH' and 'Port Harcourt' in one column", "Inconsistent spellings"),
         ("The word 'Amount' appears again halfway down the column", "Repeated headers, total rows"),
         ("A name breaks onto two lines inside one cell", "Hidden characters"),
         ("'IKEJA', 'ikeja' and 'Ikeja'", "Inconsistent case"),
         ("A rating cell is simply empty", "Missing values"),
         ("Every 20th row of a bank export is empty", "Blank rows / empty columns"),
         ("'Ã©' appears where 'é' should be", "Garbled characters")]
_g, _n = _probquiz("2.5.2", _q252)
I["2.5.2"] = [LV("New file, same problems: name each one", _g, [
    ("Read a line; the class picks the problem from the list above (column F drop-down)", "✔ shows which topic fixes it"),
    ("After a wrong answer, ask the class to find the matching example in the 2.5.1 orders", "Each problem here also appears in that export"),
], reset=f"Reset: select @F2:@F{_n} and press Delete", dv=[(f"@F2:@F{_n}", {"validate": "list", "source": "={Problem:}"})],
    cf=[(f"@I2:@I{_n}", '=LEFT(@I2,1)="✔"', "good"), (f"@I2:@I{_n}", '=LEFT(@I2,1)="✘"', "bad")])]

_q253 = [("The Sales column is left-aligned with green triangles", "Numbers stored as text"),
         ("A guest booked for 2 July but the sheet says 7 February", "Day and month swapped"),
         ("A ₦4,500 bottle of oil keyed as ₦450,000", "Keying errors, outliers"),
         ("'Kano - Nassarawa' in one Office cell", "Combined values"),
         ("'7.5%' cannot be multiplied by the loan", "Percent as text"),
         ("Account 0012345678 shows as 12345678", "Leading zeros lost / E+"),
         ("'2 crates' and '24 bottles' in one Qty column", "Mixed units"),
         ("A patient aged -3", "Impossible values"),
         ("Product code 'P7' when the list says 'P007'", "Codes not in lookup"),
         ("'2025/03/01' and '1-Mar-25' in one column, both left-aligned", "Dates as text, mixed formats")]
_g, _n = _probquiz("2.5.3", _q253)
I["2.5.3"] = [LV("New file, same problems: name each one (11 to 20)", _g, [
    ("Read a line; the class picks the problem from the list above", "✔ shows which topic fixes it"),
    ("Stop at the oil price", "It is a real number, positive and well formatted, yet wrong: only a business rule catches it (2.5.12)"),
], reset=f"Reset: select @F2:@F{_n} and press Delete", dv=[(f"@F2:@F{_n}", {"validate": "list", "source": "={Problem:}"})],
    cf=[(f"@I2:@I{_n}", '=LEFT(@I2,1)="✔"', "good"), (f"@I2:@I{_n}", '=LEFT(@I2,1)="✘"', "bad")])]

d = B("2.5.4")
_dup = d[d.duplicated()]
_last = d.index[d.PatientID == _dup.PatientID.iloc[-1]][-1] + 1
I["2.5.4"] = [LV("Duplicate or readmission?", [
    [SP("Rows"), None, None, None, OUT("=ROWS({PatientID:})", "int")],
    [SP("Unique PatientIDs"), None, None, None, OUT("=ROUND(SUMPRODUCT(1/COUNTIF({PatientID:},{PatientID:})),0)", "int")],
    [SP("Rows that repeat an ID"), None, None, None, OUT("=@F1-@F2", "int")],
    [SP("Rows that repeat an ID AND its AdmitDate"), None, None, None,
     OUT("=ROUND(ROWS({PatientID:})-SUMPRODUCT(1/COUNTIFS({PatientID:},{PatientID:},{AdmitDate:},{AdmitDate:})),0)", "int",
         ans=len(_dup))],
    [None],
    [SP("Total billed as the sheet stands"), None, None, None, OUT("=SUM({Bill:})", "naira")],
    [SP("Total with each ID counted once"), None, None, None, OUT("=SUMPRODUCT({Bill:}/COUNTIF({PatientID:},{PatientID:}))", "naira")],
    [SP("Over-billed"), None, None, None, OUT("=@F6-@F7", "naira")],
], [
    ("Read @F1:@F8", f"{len(d)} rows, {d.PatientID.nunique()} patients: {len(_dup)} duplicates over-bill by ₦{d.Bill.sum() - d.drop_duplicates().Bill.sum():,}"),
    (f"Ask: 'Is every repeated ID a mistake?' Change {{AdmitDate@{_last}}} to 2025-02-10", "Repeat by ID: still 3. Repeat by ID AND date: 2. That patient came back: a readmission, not a duplicate"),
    ("Ask: 'Which columns should Remove Duplicates compare?'", "All of them (or ID + date). Ticking PatientID only would delete a real readmission"),
    ("Change the date back, select the block > Data > Remove Duplicates (all columns) > OK", f"{len(_dup)} removed. Then Ctrl+Z"),
], reset=f"Reset: {{AdmitDate@{_last}}} back to {d.AdmitDate[_last - 1]}; Ctrl+Z after any Remove Duplicates",
    cf=[("@F3:@F4", "=@F3>0", "bad"), ("@F8", "=@F8>0", "bad")])]

d = B("2.5.5")
_ne, _nel = int((d.Category == "Electronics").sum()), int((d.Category == "Elec").sum())
I["2.5.5"] = [LV("Replace All: the right way and the wrong way", [
    [SP("'Elec' cells"), None, None, None, OUT('=COUNTIF({Category:},"Elec")', "int")],
    [SP("'Electronics' cells"), None, None, None, OUT('=COUNTIF({Category:},"Electronics")', "int")],
    [SP("Electronics sales (SUMIF)"), None, None, None, OUT('=SUMIF({Category:},"Electronics",{Sales:})', "naira")],
    [SP("Damaged cells ('Electronicstronics')"), None, None, None, OUT('=COUNTIF({Category:},"*tronicstronics*")', "int")],
    [None],
    [SP("Tick 'Match entire cell contents'?"), None, None, None, IN("Yes")],
    [SP("Preview: what 'Electronics' would become"), None, None, None,
     OUT('=IF(@F6="Yes","Electronics",SUBSTITUTE("Electronics","Elec","Electronics"))', span=3)],
], [
    ("Read @F1:@F3", f"{_nel} 'Elec' rows are missing from the Electronics total"),
    ("Set @F6 to No and read @F7", "'Electronicstronics': without the tick, 'Elec' inside 'Electronics' is replaced too"),
    ("Now do it wrong for real: select {Category:} > Ctrl+H > Elec → Electronics, no tick > Replace All", f"{_nel + _ne} replacements; @F4 shows {_ne} damaged cells"),
    ("Ctrl+Z. Repeat with 'Match entire cell contents' ticked", f"{_nel} replacements, @F1 = 0, @F4 = 0, and the Electronics total jumps"),
], reset="Reset: Ctrl+Z; Yes in @F6", dv=[("@F6", ["Yes", "No"])],
    cf=[("@F1", "=@F1>0", "bad"), ("@F4", "=@F4>0", "bad"), ("@F7", '=@F7<>"Electronics"', "bad")])]

d = B("2.5.6")
_ntxt = int(sum(isinstance(v, str) for v in d.LoanAmount))
_true = int(sum(float(v) for v in d.LoanAmount))
I["2.5.6"] = [LV("Text numbers: find them, convert them, prove it", [
    [SP("Amounts stored as text"), None, None, None, OUT("=COUNTA({LoanAmount:})-COUNT({LoanAmount:})", "int")],
    [SP("SUM (what a report shows)"), None, None, None, OUT("=SUM({LoanAmount:})", "naira")],
    [SP("True total (SUMPRODUCT(--…))"), None, None, None, OUT("=SUMPRODUCT(--{LoanAmount:})", "naira")],
    [SP("Missing from the report"), None, None, None, OUT("=@F3-@F2", "naira"),
     CHK('=IF(@F4=0,"✔ report is right","✘ report is short")')],
    [None],
    [SP("AVERAGE of InterestRate"), None, None, None, OUT('=IFERROR(AVERAGE({InterestRate:}),"none: every rate is text (AVERAGE gives #DIV/0!)")', "pct", span=3)],
    [SP("Loan to price"), None, None, None, IN(d.LoanID[1])],
    [SP("Yearly interest = VALUE(amount) × VALUE(rate)"), None, None, None,
     OUT("=VALUE(INDEX({LoanAmount:},MATCH(@F7,{LoanID:},0)))*VALUE(INDEX({InterestRate:},MATCH(@F7,{LoanID:},0)))", "naira")],
], [
    ("Read @F1:@F4", f"{_ntxt} text amounts: the report is short by ₦{_true - int(sum(v for v in d.LoanAmount if not isinstance(v, str))):,}"),
    ("Select {LoanAmount:} > click the green triangle > Convert to Number", f"@F1 = 0 and SUM = ₦{_true:,}: ✔"),
    ("Point at @F6", "AVERAGE finds no numbers at all: every rate is text like '27%'"),
    ("Select {InterestRate:} > Data > Text to Columns > Finish", "The rates become real percentages and @F6 shows the average"),
    ("Change @F7 to other loans", "VALUE converts on the fly when you cannot change the source"),
], reset="Reset: Ctrl+Z twice (both conversions)", dv=[("@F7", list(d.LoanID))],
    cf=[("@F1", "=@F1>0", "bad"), ("@G4", '=LEFT(@G4,1)="✔"', "good"), ("@G4", '=LEFT(@G4,1)="✘"', "bad")])]

d = B("2.5.7")
_vis = lambda x: f'SUBSTITUTE(SUBSTITUTE({x}," ","·"),CHAR(10),"↵")'
I["2.5.7"] = [LV("Make the invisible visible", [
    [SP("Customer row"), None, None, None, IN(3, "int")],
    [SP("Or type your own messy text"), None, None, None, IN(None, span=3)],
    [SP("Text being cleaned"), None, None, None, OUT('=IF(@F2<>"",@F2,INDEX({Customer:},@F1))', span=3)],
    [None],
    [H("Version", span=4), None, None, None, H("Shown with · for spaces and ↵ for line breaks", span=3), None, None, H("Length")],
    [C("Raw", span=4), None, None, None, OUT(f"={_vis('@F3')}", span=3), None, None, OUT("=LEN(@F3)", "int")],
    [C("TRIM only", span=4), None, None, None, OUT(f"={_vis('TRIM(@F3)')}", span=3), None, None, OUT("=LEN(TRIM(@F3))", "int")],
    [C("TRIM(CLEAN()): removes the break", span=4), None, None, None, OUT(f"={_vis('TRIM(CLEAN(@F3))')}", span=3), None, None,
     OUT("=LEN(TRIM(CLEAN(@F3)))", "int")],
    [C("TRIM(SUBSTITUTE(…,CHAR(10),\" \")): break → space", span=4), None, None, None,
     OUT("=" + _vis('TRIM(SUBSTITUTE(@F3,CHAR(10)," "))'), span=3), None, None, OUT('=LEN(TRIM(SUBSTITUTE(@F3,CHAR(10)," ")))', "int")],
    [None],
    [SP("Names in the list that need cleaning"), None, None, None,
     OUT('=SUMPRODUCT(--(LEN({Customer:})<>LEN(TRIM(SUBSTITUTE({Customer:},CHAR(10)," ")))))', "int")],
], [
    ("Row 3 is Chinedu↵Eze. Read the four versions", "TRIM keeps the break; CLEAN glues the names (ChineduEze); SUBSTITUTE then TRIM gives Chinedu Eze"),
    ("Change @F1 to 1, then 2", "·· at the start and end, or two dots in the middle: TRIM leaves exactly one space between words"),
    ("Type your own name in @F2 with extra spaces", "The class sees every hidden space and the length drop"),
], reset="Reset: 3 in @F1; delete @F2", dv=[("@F1", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": len(d)})],
    cf=[("@I6:@I9", "=@I6<@$I$6", "good")])]

d = B("2.5.8")
_std = ["HMO", "NHIA", "Out of pocket"]
_g258 = [[H("Payer (standard)", span=3), None, None, H("Rows"), H("Bill total"), H("", span=2)]]
for i, p in enumerate(_std, 2):
    _g258.append([C(p, span=3), None, None, OUT(f'=COUNTIF({{Payer:}},"{p}")', "int"), OUT(f'=SUMIF({{Payer:}},"{p}",{{Bill:}})', "naira")])
_g258 += [[C("Not matched (H.M.O, out-of-pocket…)", span=3), None, None, OUT("=ROWS({Payer:})-SUM(@E2:@E4)", "int"),
           OUT("=SUM({Bill:})-SUM(@F2:@F4)", "naira")],
          [None],
          [SP("Spellings COUNTIF treats as different", 3), None, None, OUT("=ROUND(SUMPRODUCT(1/COUNTIF({Payer:},{Payer:})),0)", "int")]]
_hmo_dot = int((d.Payer == "H.M.O").sum())
_oop = int(d.Payer.str.contains("-").sum())
I["2.5.8"] = [LV("Standardise and watch the totals settle", _g258, [
    ("Read the table", f"COUNTIF ignores case, so 'hmo' and 'Hmo' already count as HMO. But H.M.O and out-of-pocket ({_hmo_dot + _oop} rows) are lost"),
    ("Select {Payer:} > Ctrl+H > Find . (a full stop) > Replace with nothing > Replace All", "H.M.O joins HMO; Not matched drops"),
    ("Ctrl+H > Find - > Replace with a space > Replace All", "Not matched = 0. Every naira now has a standard payer; 3 spellings left"),
    ("Ask: 'COUNTIF is happy. Are we done?'", "No: Power Query and EXACT are case-sensitive. Finish with a helper =PROPER(…) or =UPPER(…) column (tasks below)"),
], reset="Reset: Ctrl+Z twice",
    cf=[("@E5:@F5", "=@E$5>0", "bad"), ("@E5:@F5", "=@E$5=0", "good")])]

d = B("2.5.9")
_t = "INDEX({Submitted_text:},@F5)"
_mk = 'SUMPRODUCT(MIN(--(RIGHT({Submitted_text:},4)&MID({Submitted_text:},4,2)&LEFT({Submitted_text:},2))))'

I["2.5.9"] = [LV("Is it a date or does it only look like one?", [
    [SP("Type a date the way a user might"), None, None, None, IN("2025.02.04", span=2)],
    [SP("Excel stored it as"), None, None, None,
     OUT('=IF(ISNUMBER(@F1),"✔ a real date: "&TEXT(@F1,"d mmmm yyyy"),"✘ text: cannot sort, filter or group")', span=4)],
    [SP("Rule: the answer depends on this PC's date setting (Control Panel > Region)"), None, None, None, None],
    [None],
    [SP("Application row"), None, None, None, IN(1, "int")],
    [SP("Submitted_text"), None, None, None, OUT(f"={_t}")],
    [SP("Rebuilt with DATE(RIGHT, MID, LEFT)"), None, None, None,
     OUT(f"=DATE(RIGHT({_t},4),MID({_t},4,2),LEFT({_t},2))", "date"), OUT('=TEXT(@F7,"dddd")')],
    [None],
    [SP("Earliest submission: MIN of the text column"), None, None, None, OUT("=MIN({Submitted_text:})", "int")],
    [SP("Earliest submission: MIN of the rebuilt dates"), None, None, None,
     OUT("=MIN(DATE(RIGHT({Submitted_text:},4),MID({Submitted_text:},4,2),LEFT({Submitted_text:},2)))", "date",
         ans=(pd.to_datetime(d.Submitted_text, format="%d/%m/%Y").min() - pd.Timestamp("1899-12-30")).days, dyn=True)],
], [
    ("Read @F2", "2025.02.04 is text: dots are not a date separator Excel knows"),
    ("Type 04/02/2025 in @F1", "On a Nigerian/UK setting: 4 February. On a US setting: 2 April. The same keys, two different dates"),
    ("Type 2025-02-04 in @F1", "✔ on every PC: year-month-day is never ambiguous"),
    ("Point at @F9:@F10", f"MIN of the text column returns 0: text is invisible to maths. Rebuilt: {d.Submitted_text.iloc[0]}"),
    ("Change @F5 to other rows", "DATE rebuilds each one from its pieces; TEXT(…,\"dddd\") proves it is a real date"),
], reset="Reset: type 2025.02.04 in @F1 (it stays text); 1 in @F5",
    dv=[("@F5", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": len(d)})],
    cf=[("@F2", '=LEFT(@F2,1)="✔"', "good"), ("@F2", '=LEFT(@F2,1)="✘"', "bad"), ("@F9", "=@F9=0", "bad")], ok_empty=["@F3"])]

d = B("2.5.10")
_ci10 = "{CheckIn_imported:}"
_mon = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
_m4i = sum(1 for x in d.CheckIn_imported if x.month == 4)
_m4c = sum(1 for x in d.CheckIn_imported if x.day == 4)
I["2.5.10"] = [LV("Swap it back: which month really was busy?", [
    [SP("Booking"), None, None, None, IN(d.BookingID[0])],
    [SP("Imported check-in (wrong)"), None, None, None, OUT(f"=INDEX({_ci10},MATCH(@F1,{{BookingID:}},0))", "date"),
     OUT('=TEXT(@F2,"d mmm")')],
    [SP("Corrected = DATE(YEAR, DAY, MONTH)"), None, None, None, OUT("=DATE(YEAR(@F2),DAY(@F2),MONTH(@F2))", "date"),
     OUT('=TEXT(@F3,"d mmm")')],
    [SP("Check-out (corrected + Nights)"), None, None, None, OUT("=@F3+INDEX({Nights:},MATCH(@F1,{BookingID:},0))", "date")],
    [None],
    [SP("Month to count"), None, None, None, IN(4, "int"), OUT('=TEXT(DATE(2025,@F6,1),"mmmm")')],
    [SP("Check-ins that month: imported"), None, None, None, OUT(f'=COUNTIFS({_ci10},">="&DATE(2025,@F6,1),{_ci10},"<"&DATE(2025,@F6+1,1))', "int")],
    [SP("Check-ins that month: corrected"), None, None, None, OUT(f"=SUMPRODUCT(--(DAY({_ci10})=@F6))", "int", ans=_m4c)],
], [
    ("Read @F2:@F4", f"{d.BookingID[0]}: imported {d.CheckIn_imported[0]:%d %b}, really {d.CheckIn_imported[0].replace(month=d.CheckIn_imported[0].day, day=d.CheckIn_imported[0].month):%d %b}"),
    ("Read @F7:@F8 for April", f"Imported says {_m4i} check-in(s) in April; corrected says {_m4c}. Staffing planned on the wrong month"),
    ("Change @F6 through the months", "Every month's count moves: one bad import distorts the whole calendar"),
    ("Ask: 'Why did 25/04/2025 not get swapped?'", "There is no month 25: Excel left it as text. Swaps hide only in days 1-12, so check those first"),
], reset=f"Reset: {d.BookingID[0]} in @F1; 4 in @F6", dv=[("@F1", list(d.BookingID)), ("@F6", list(range(1, 13)))],
    cf=[("@F7:@F8", "=@$F$7<>@$F$8", "pick")])]


d = B("2.5.11")
_r = "{Rating:}"
_real = [v for v in d.Rating if isinstance(v, (int, float)) and v == v and 1 <= v <= 5]
I["2.5.11"] = [LV("Same ratings, three averages: you decide", [
    [H("What is in the Rating column", span=4), None, None, None, H("Count")],
    [C("Real ratings 1-5", span=4), None, None, None, OUT(f'=COUNTIFS({_r},">=1",{_r},"<=5")', "int")],
    [C("Blank, 'N/A' or '-' (no rating given)", span=4), None, None, None, OUT(f'=COUNTBLANK({_r})+COUNTIF({_r},"N/A")+COUNTIF({_r},"-")', "int")],
    [C("0 (not on the 1-5 scale: a placeholder)", span=4), None, None, None, OUT(f"=COUNTIF({_r},0)", "int")],
    [None],
    [SP("Treat 'no rating' and 0 as"), None, None, None, IN("Leave them out", span=2)],
    [SP("Average rating reported"), None, None, None,
     OUT(f'=IF(@F6="Leave them out",AVERAGEIFS({_r},{_r},">=1",{_r},"<=5"),IF(@F6="Count them as 0",SUM({_r})/ROWS({_r}),'
         f'(SUM({_r})+3*(@F3+@F4))/ROWS({_r})))', "dec2")],
    [SP("Riders rated (the 'n' to report beside it)"), None, None, None,
     OUT('=IF(@F6="Leave them out",@F2,ROWS({Rating:}))', "int")],
], [
    ("Read @F2:@F4", f"{len(_real)} real ratings; the rest are 'no rating' in four disguises"),
    ("Read @F7", f"Leaving them out: {sum(_real) / len(_real):.2f} from {len(_real)} riders"),
    ("Change @F6 to 'Count them as 0'", f"{sum(_real) / len(d):.2f}: the riders look terrible because customers skipped the survey"),
    ("Change @F6 to 'Fill with 3 (neutral)'", "A made-up number: it looks tidy but invents data"),
    ("Ask: 'Which would you put in the board report?'", "Leave them out, and always report n beside the average"),
], reset="Reset: 'Leave them out' in @F6", dv=[("@F6", ["Leave them out", "Count them as 0", "Fill with 3 (neutral)"])],
    cf=[("@F7", '=@$F$6<>"Leave them out"', "bad"), ("@F7", '=@$F$6="Leave them out"', "good")])]

d = B("2.5.12")
_med = float(pd.Series(d.Bill).median())
I["2.5.12"] = [LV("Set the rules, catch the keying errors", [
    [H("Business rule", span=3), None, None, H("Limit"), H("Rows broken")],
    [C("Age cannot be above", span=3), None, None, IN(120, "int"), OUT('=COUNTIF({Age:},">"&@E2)', "int")],
    [C("Length of stay cannot be below", span=3), None, None, IN(0, "int"), OUT('=COUNTIF({LOS:},"<"&@E3)', "int")],
    [C("Bill cannot be more than … × the median bill", span=3), None, None, IN(10, "int"),
     OUT('=COUNTIF({Bill:},">"&@E4*MEDIAN({Bill:}))', "int")],
    [None],
    [SP("Rows to send back to the ward clerk", 3), None, None, OUT("=SUM(@F2:@F4)", "int"),
     CHK('=IF(@E6=0,"✔ passes every rule","✘ query these first")')],
], [
    ("Read the table", "3 rows break a rule: an age of 230, a stay of -2 days and a ₦24,000,000 bill"),
    ("Change the Age limit @E2 to 70", f"{int((d.Age > 70).sum())} more flagged, but they are real elderly patients: a rule set too tight cries wolf"),
    ("Set @E2 back to 120. Retype {Age@4} as 23 (the clerk confirms it)", "Age row clears: 3 → 2"),
    ("Change @E4 to 2", f"Big but genuine bills (the ₦{int(d.Bill.nlargest(2).iloc[1]):,} fracture) get flagged: keep the multiple at 10"),
], reset="Reset: 120, 0, 10 in @E2:@E4; retype 230 in {Age@4}",
    cf=[("@F2:@F4", "=@F2>0", "bad"), ("@F2:@F4", "=@F2=0", "good"), ("@F6", '=LEFT(@F6,1)="✘"', "bad"), ("@F6", '=LEFT(@F6,1)="✔"', "good")])]

d = B("2.5.13")
_gap = d.index[d.ListingID.isna()][0] + 1
I["2.5.13"] = [LV("Where does the list really end?", [
    [SP("Rows in the block"), None, None, None, OUT("=ROWS({ListingID:})", "int")],
    [SP("Listings (filled ListingID)"), None, None, None, OUT("=COUNTA({ListingID:})", "int")],
    [SP("Spacer rows"), None, None, None, OUT("=@F1-@F2", "int")],
    [SP("Ctrl+↓ from the first ListingID stops after listing"), None, None, None,
     OUT('=IFERROR(INDEX({ListingID:},SUMPRODUCT(MATCH(TRUE,INDEX({ListingID:}="",0),0))-1),"the end: no gaps")', ans=d.ListingID[_gap - 2])],
    [SP("Filled cells in the Unused column"), None, None, None, OUT("=COUNTA({Unused:})", "int"),
     CHK('=IF(@F5=0,"empty: safe to delete","has data: keep it")')],
    [SP("Status"), None, None, None, OUT('=IF(AND(@F3=0,@F5=0),"✔ one solid block","✘ gaps will cut sorts, filters and PivotTables short")', span=4)],
], [
    ("Click {ListingID@1} and press Ctrl+↓", f"It stops at {d.ListingID[_gap - 2]}: Excel thinks the list ends at the first gap. A sort or filter would miss the rest"),
    ("Select the block > F5 > Special > Blanks", "Every empty cell lights up: 3 spacer rows and the Unused column"),
    ("Delete the 3 spacer rows (Ctrl+click their row numbers > right-click > Delete)", "@F3 = 0, and Ctrl+↓ now runs to the last listing"),
    ("Right-click the Unused column header > Delete", "✔ one solid block"),
], reset="Reset: Ctrl+Z until the 3 spacer rows and the Unused column are back",
    cf=[("@F6", '=LEFT(@F6,1)="✔"', "good"), ("@F6", '=LEFT(@F6,1)="✘"', "bad"), ("@F3", "=@F3>0", "bad")])]

d = B("2.5.14")
_tx = d[(d.TxnID != "TOTAL") & (d.TxnID != "TxnID")]
_am = "{Amount:}"
I["2.5.14"] = [LV("Double-counting detector", [
    [SP("TOTAL rows inside the data"), None, None, None, OUT('=COUNTIF({TxnID:},"TOTAL")', "int")],
    [SP("Repeated header rows"), None, None, None, OUT('=COUNTIF({TxnID:},"TxnID")', "int")],
    [SP("SUM of the whole column"), None, None, None, OUT(f"=SUM({_am})", "naira")],
    [SP("Real transactions only"), None, None, None, OUT(f'=SUMIFS({_am},{{TxnID:}},"<>TOTAL",{{TxnID:}},"<>TxnID")', "naira")],
    [SP("Average 'transaction'"), None, None, None, OUT(f'=AVERAGE({_am})', "naira"),
     OUT(f'=AVERAGEIFS({_am},{{TxnID:}},"<>TOTAL",{{TxnID:}},"<>TxnID")', "naira")],
    [SP("Check"), None, None, None, OUT('=IF(@F3=@F4,"✔ no double counting","✘ the report is "&TEXT(@F3/@F4,"0.0")&" × too big")', span=4)],
], [
    ("Read @F3:@F6", f"SUM is ₦{int(sum(v for v in d.Amount if not isinstance(v, str))):,}: every page TOTAL is added on top of its own rows. The real figure is ₦{int(_tx.Amount.sum()):,}"),
    ("Point at @F5:@G5", "Even the average is wrong: the TOTAL rows look like huge transactions"),
    ("Filter {TxnID:}: tick only TOTAL and TxnID > select the visible rows > Delete Row > clear the filter", "✔: the two totals agree and the column is one clean list"),
], reset="Reset: Ctrl+Z (the deleted rows come back)",
    cf=[("@F6", '=LEFT(@F6,1)="✔"', "good"), ("@F6", '=LEFT(@F6,1)="✘"', "bad"), ("@F1:@F2", "=@F1>0", "bad")])]

d = B("2.5.15")
I["2.5.15"] = [LV("Preview the split before you click Finish", [
    [SP("Staff row"), None, None, None, IN(1, "int")],
    [SP("Column to split"), None, None, None, IN("FullName", span=2)],
    [SP("Text"), None, None, None, OUT('=INDEX(IF(@F2="FullName",{FullName:},{Office:}),@F1)', span=3)],
    [SP("Delimiter"), None, None, None, OUT('=IF(@F2="FullName",",","-")')],
    [H("", span=4), None, None, None, H("Part 1"), H("Part 2", span=2)],
    [C("Text to Columns gives", span=4), None, None, None, OUT('=LEFT(@F3,FIND(@F4,@F3)-1)'),
     OUT('=MID(@F3,FIND(@F4,@F3)+1,99)', span=2)],
    [C("Shown with · for spaces", span=4), None, None, None, OUT('=SUBSTITUTE(@F6," ","·")'), OUT('=SUBSTITUTE(@G6," ","·")', span=2)],
    [None],
    [SP("Destination"), None, None, None, IN("Same place (default)", span=3)],
    [SP("Result"), None, None, None,
     OUT('=IF(@F9="Same place (default)",IF(@F2="FullName","✘ Part 2 overwrites the Office column","✔ nothing to the right of Office"),"✔ safe: the split lands in empty columns")', span=4)],
], [
    ("Read rows 6-7 for row 1", f"{d.FullName[0].split(',')[0]} | ·{d.FullName[0].split(',')[1].strip()}: the part after the comma starts with a space (TRIM it)"),
    ("Point at @F10", "✘: Text to Columns writes Part 2 into the next column, which is Office. Excel only asks once and many click OK"),
    ("Change @F9 to 'An empty column (Destination box)'", "✔: always give Text to Columns an empty destination"),
    ("Change @F2 to Office and step @F1 through the rows", "Area | State, with a space on each side of the dash"),
    ("Do it for real: select {FullName:} > Data > Text to Columns > Delimited > Comma > Destination: an empty column > Finish", "Two new columns; Office is untouched"),
], reset="Reset: 1 in @F1, FullName in @F2, 'Same place (default)' in @F9; delete the split columns",
    dv=[("@F1", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": len(d)}), ("@F2", ["FullName", "Office"]),
        ("@F9", ["Same place (default)", "An empty column (Destination box)"])],
    cf=[("@F10", '=LEFT(@F10,1)="✔"', "good"), ("@F10", '=LEFT(@F10,1)="✘"', "bad")])]

d = B("2.5.16")
_dv = "{Delivered:}"
_num = f'SUBSTITUTE(SUBSTITUTE({_dv}," kg","")," t","")'
_kg = sum(float(v.split()[0]) * (1000 if v.endswith(" t") else 1) for v in d.Delivered)
_naive = sum(float(v.split()[0]) for v in d.Delivered)
_r2 = row_of(d, d.Delivered.str.endswith(" t"))
I["2.5.16"] = [LV("Add apples to apples: everything in kg", [
    [SP("Rows in kg / in tonnes"), None, None, None, OUT('=COUNTIF({Delivered:},"* kg")'), OUT('=COUNTIF({Delivered:},"* t")')],
    [SP("Rows with an unknown unit"), None, None, None, OUT('=ROWS({Delivered:})-@F1-@G1', "int")],
    [SP("Naive total (numbers only, units ignored)"), None, None, None, OUT(f'=IFERROR(SUMPRODUCT(--{_num}),"✘ unknown unit")', "#,##0.00")],
    [SP("Correct total in kg"), None, None, None,
     OUT(f'=IFERROR(SUMPRODUCT(--{_num},1+999*(RIGHT({_dv},2)=" t")),"✘ fix the unknown unit first")', "#,##0")],
    [SP("In tonnes"), None, None, None, OUT('=IFERROR(@F4/1000,"")', "#,##0.000")],
], [
    ("Read @F3:@F4", f"Adding the bare numbers gives {_naive:,.2f}: kg and tonnes mixed. Correct: {_kg:,.0f} kg"),
    (f"Retype {{Delivered@{_r2}}} ({d.Delivered[_r2 - 1]}) as {float(d.Delivered[_r2 - 1].split()[0]) * 1000:.0f} kg", "The correct total does not move; the naive one jumps: the same harvest, a different unit"),
    (f"Type 1.5 tonnes in {{Delivered@{_r2}}}", "Unknown unit: 1, and the totals refuse to add. Agree one spelling per unit before you convert"),
], reset=f"Reset: type {d.Delivered[_r2 - 1]} in {{Delivered@{_r2}}}",
    cf=[("@F2", "=@F2>0", "bad"), ("@F3", "=@F3<>@F4", "bad"), ("@F4", "=ISNUMBER(@F4)", "good")])]

d = B("2.5.17")
I["2.5.17"] = [LV("Type it as a number, type it as text", [
    [H("You type 08031234567 into…", span=4), None, None, None, H("Cell", span=2), None, H("Length"), H("Kept the 0?")],
    [C("a General cell", span=4), None, None, None, IN(None, span=2), None, OUT('=IF(@F2="","",LEN(@F2))', "int"),
     CHK('=IF(@F2="","",IF(LEFT(@F2&"",1)="0","✔","✘ 0 lost"))')],
    [C("a Text cell (formatted @ before typing)", span=4), None, None, None, IN(None, "text", span=2), None,
     OUT('=IF(@F3="","",LEN(@F3))', "int"), CHK('=IF(@F3="","",IF(LEFT(@F3&"",1)="0","✔","✘ 0 lost"))')],
    [C("a 16-digit card number, General cell", span=4), None, None, None, IN(None, "0", span=2), None, OUT('=IF(@F4="","",LEN(TEXT(@F4,"0")))', "int"),
     CHK('=IF(@F4="","",IF(RIGHT(TEXT(@F4,"0"),1)="0","✘ digit 16 became 0 (15-digit limit)","✔"))')],
    [None],
    [SP("Customer"), None, None, None, IN(d.Customer[0], span=2)],
    [SP("Stored phone (number)"), None, None, None, OUT("=INDEX({Phone_number:},MATCH(@F6,{Customer:},0))", "0", span=2)],
    [SP("Recovered: TEXT(…,\"00000000000\")"), None, None, None, OUT('=TEXT(@F7,"00000000000")', span=2), None, OUT("=LEN(@F8)", "int")],
], [
    ("Type 08031234567 in @F2", "8031234567, length 10: ✘ the 0 is gone"),
    ("Type 08031234567 in @F3 (already formatted as Text)", "08031234567, length 11: ✔"),
    ("Type 4187451234567891 in @F4", "Excel keeps 15 digits: it ends in 0. Card and long account numbers must be text"),
    ("Change @F6 through the customers", "TEXT pads the lost zeros back, because a Nigerian phone number is always 11 digits"),
    ("Ask: 'Where is the best place to stop this?'", "At import: Power Query or From Text/CSV, set the column to Text before loading (2.1.7)"),
], reset="Reset: delete @F2:@F4", dv=[("@F6", list(d.Customer))],
    cf=[("@I2:@I4", '=LEFT(@I2,1)="✔"', "good"), ("@I2:@I4", '=LEFT(@I2,1)="✘"', "bad")])]

s1, s2 = B("2.5.18", 1), B("2.5.18", 2)
_sid1, _sid2 = "{1:StoreID:}", "{2:StoreID:}"
_fix = lambda x: f'"ST"&TEXT(MID(TRIM({x}),3,5),"00")'
_ok = int(sum(s2.StoreID.str.upper().isin([s.upper() for s in s1.StoreID])))
_ok = int(sum(x.upper() in set(s2.StoreID) for x in s1.StoreID))
_bad = s1[[x.upper() not in set(s2.StoreID) for x in s1.StoreID]]
I["2.5.18"] = [LV("Why won't it match? Look closely", [
    [SP("Sales line (OrderID)"), None, None, None, IN(_bad.OrderID.iloc[0])],
    [SP("StoreID as typed, · for spaces"), None, None, None, OUT(f'=SUBSTITUTE(INDEX({_sid1},MATCH(@F1,{{1:OrderID:}},0))," ","·")')],
    [SP("Found in the store list as typed?"), None, None, None,
     OUT(f'=IF(COUNTIF({_sid2},INDEX({_sid1},MATCH(@F1,{{1:OrderID:}},0)))>0,"✔ yes","✘ no")')],
    [SP("Fixed code"), None, None, None, OUT(f"={_fix(f'INDEX({_sid1},MATCH(@F1,{{1:OrderID:}},0))')}")],
    [SP("Store for the fixed code"), None, None, None, OUT(f'=IFERROR(INDEX({{2:Store:}},MATCH(@F4,{_sid2},0)),"not found")')],
    [None],
    [SP("Sales lines that match as typed"), None, None, None, OUT(f"=SUMPRODUCT(--(COUNTIF({_sid2},{_sid1})>0))&\" / \"&ROWS({_sid1})",
                                                                   ans=f"{_ok} / {len(s1)}")],
    [SP("Sales with no store (lost from store reports)"), None, None, None,
     OUT(f"=SUMPRODUCT((COUNTIF({_sid2},{_sid1})=0)*{{1:Sales:}})", "naira")],
], [
    ("Read @F2:@F5", f"{_bad.StoreID.iloc[0]}: one digit instead of two. The fix pads it to ST0…"),
    ("Change @F1 to the line with 'ST03 ' (it ends in ·)", "A trailing space you cannot see: TRIM fixes it"),
    ("Change @F1 to a line with lowercase st02", "✔ found: COUNTIF and XLOOKUP ignore case, so only spacing and digits matter"),
    (f"Fix one at the source: retype {{1:StoreID@{row_of(s1, s1.OrderID == _bad.OrderID.iloc[0])}}} as {_bad.StoreID.iloc[0][:2]}0{_bad.StoreID.iloc[0][2:]}",
     "@F7 goes up by one and the lost sales drop"),
], reset=f"Reset: retype {_bad.StoreID.iloc[0]} in {{1:StoreID@{row_of(s1, s1.OrderID == _bad.OrderID.iloc[0])}}}; {_bad.OrderID.iloc[0]} in @F1",
    dv=[("@F1", list(s1.OrderID))],
    cf=[("@F3", '=LEFT(@F3,1)="✘"', "bad"), ("@F3", '=LEFT(@F3,1)="✔"', "good"), ("@F8", "=@F8>0", "bad")])]

d = B("2.5.19")
_rng = "{OrderID}{1}:{Sales}{n}"
I["2.5.19"] = [LV("Break it, then catch it", [
    [H("Check", span=3), None, None, H("Expected (source system)"), H("Now"), H("Pass?")],
    [C("Rows", span=3), None, None, TY(len(d), "int"), OUT("=COUNTA({OrderID:})", "int"), CHK('=IF(@F2=@E2,"✔","✘")')],
    [C("Total sales", span=3), None, None, TY(int(d.Sales.sum()), "naira"), OUT("=SUM({Sales:})", "naira"), CHK('=IF(@F3=@E3,"✔","✘")')],
    [C("Blank cells", span=3), None, None, TY(0, "int"), OUT(f"=COUNTBLANK({_rng})", "int"), CHK('=IF(@F4=@E4,"✔","✘")')],
    [C("Duplicate OrderIDs", span=3), None, None, TY(0, "int"),
     OUT("=ROUND(COUNTA({OrderID:})-SUMPRODUCT(({OrderID:}<>\"\")/(COUNTIF({OrderID:},{OrderID:})+({OrderID:}=\"\"))),0)", "int"),
     CHK('=IF(@F5=@E5,"✔","✘")')],
    [C("OrderDates that are real dates", span=3), None, None, TY(len(d), "int"), OUT("=COUNT({OrderDate:})", "int"), CHK('=IF(@F6=@E6,"✔","✘")')],
    [C("Qty not a whole number 1 or more", span=3), None, None, TY(0, "int"),
     OUT('=COUNTA({Qty:})-SUMPRODUCT(--ISNUMBER({Qty:}),--({Qty:}>=1),--({Qty:}=INT({Qty:})))', "int", ans=0), CHK('=IF(@F7=@E7,"✔","✘")')],
    [None],
    [SP("Verdict", 3), None, None, OUT('=IF(COUNTIF(@G2:@G7,"✘")=0,"✔ CLEAN: safe to share","✘ "&COUNTIF(@G2:@G7,"✘")&" check(s) failed")', span=3)],
], [
    ("Read the checklist", "All ✔: the cleaned file matches the source system"),
    ("Ask the class to look away. A volunteer changes ONE cell (delete a Sales value, retype an OrderID as another, type 2.5 in Qty, or type a date as text)",
     "One or two checks turn ✘"),
    ("The class reads which check failed and finds the cell", "The checklist points to the kind of fault, not just 'something is wrong'"),
    ("Ctrl+Z and repeat with another volunteer", "Every fault is caught by at least one check"),
], reset="Reset: Ctrl+Z after each round; all checks ✔",
    cf=[("@G2:@G7", '=@G2="✔"', "good"), ("@G2:@G7", '=@G2="✘"', "bad"), ("@E9", '=LEFT(@E9,1)="✔"', "good"), ("@E9", '=LEFT(@E9,1)="✘"', "bad")])]


# ============================================================================================================== 2.6
def _pqtrim(x):
    """Power Query Text.Trim: outer spaces only (Excel's TRIM also squeezes inner runs)."""
    s = f"FIND(LEFT(TRIM({x}),1),{x})"
    ch = f"RIGHT(TRIM({x}),1)"
    e = f'FIND("¦",SUBSTITUTE({x},{ch},"¦",LEN({x})-LEN(SUBSTITUTE({x},{ch},""))))'
    return f'IF(TRIM({x})="","",MID({x},{s},{e}-{s}+1))'


def _vz(x):
    return f'SUBSTITUTE({x}," ","·")'


d = B("2.6.1")
_ntest = int(d.StaffID.str.startswith("TEST").sum())
I["2.6.1"] = [LV("Robust or fragile? Next month's export decides", [
    [SP("TEST rows at the bottom next month"), None, None, None, IN(_ntest, "int")],
    [SP("Next month the export adds a 'Region' column?"), None, None, None, IN("No")],
    [None],
    [H("Step", span=4), None, None, None, H("Next month's result", span=4)],
    [C("Remove Bottom Rows: 2", span=4), None, None, None,
     OUT(f'=IF(@F1={_ntest},"✔ the {_ntest} TEST rows go",IF(@F1>{_ntest},"✘ "&(@F1-{_ntest})&" TEST row(s) stay in the payroll",'
         f'"✘ "&({_ntest}-@F1)&" real staff deleted"))', span=4)],
    [C("Filter: StaffID does not begin with TEST", span=4), None, None, None, OUT('="✔ every TEST row goes, however many"', span=4)],
    [C("Remove Columns: Notes, SyncCode", span=4), None, None, None,
     OUT('=IF(@F2="Yes","✔ Region comes through","✔ 5 columns")', span=4)],
    [C("Remove Other Columns (keep the 5)", span=4), None, None, None,
     OUT('=IF(@F2="Yes","✘ Region is silently dropped","✔ 5 columns")', span=4)],
    [None],
    [SP("Real staff in tRemove now"), None, None, None, OUT('=COUNTIF(tRemove[StaffID],"EMP*")', "int"),
     L("TEST rows"), OUT('=COUNTIF(tRemove[StaffID],"TEST*")', "int")],
], [
    ("Do the topic steps in the editor: remove Notes and SyncCode, Remove Bottom Rows 2", f"{len(d) - _ntest} staff, 5 columns"),
    ("Change @F1 to 3 (an extra test row next month)", "✘ one TEST row reaches the payroll. Change it to 1: ✘ a real employee is deleted"),
    ("Ask: 'Which step never needs editing?'", "The filter on StaffID: it removes by meaning, not by position"),
    ("Set @F2 to Yes", "Remove Columns lets a new column through; Remove Other Columns drops it. Choose deliberately"),
], reset=f"Reset: {_ntest} in @F1; No in @F2", dv=[("@F2", ["Yes", "No"])],
    cf=[("@F5:@F8", '=LEFT(@F5,1)="✔"', "good"), ("@F5:@F8", '=LEFT(@F5,1)="✘"', "bad")])]

d = B("2.6.2")
_cat = "tBlank[BookingID]&tBlank[CheckIn]&tBlank[RoomType]&tBlank[Nights]&tBlank[Revenue]"
_nb = int(d.BookingID.isna().sum())
I["2.6.2"] = [LV("Blank, or does it only look blank?", [
    [SP("Rows in tBlank"), None, None, None, OUT("=ROWS(tBlank)", "int")],
    [SP("Rows that LOOK blank"), None, None, None, OUT(f"=SUMPRODUCT(--(LEN(TRIM({_cat}))=0))", "int")],
    [SP("Rows that ARE blank (Power Query will remove)"), None, None, None, OUT(f"=SUMPRODUCT(--(LEN({_cat})=0))", "int")],
    [SP("Bookings after Remove Blank Rows"), None, None, None, OUT("=@F1-@F3", "int")],
    [SP("Check"), None, None, None,
     OUT('=IF(@F2=@F3,"✔ every empty-looking row will go","✘ "&(@F2-@F3)&" row(s) hold only spaces and will survive")', span=4)],
], [
    ("Read @F1:@F4", f"{_nb} blank rows: Remove Blank Rows leaves {len(d) - _nb} bookings"),
    (f"Click {{BookingID@{d.index[d.BookingID.isna()][1] + 1}}} and type a single space, Enter", "It still looks empty, but ✘: Power Query sees a value and keeps the row"),
    ("Ask: 'How do you catch this in Power Query?'", "Select all columns > Format > Trim first, then Remove Blank Rows"),
    ("Do the topic steps in the editor", "The row with a space survives until Trim runs first"),
], reset=f"Reset: select {{BookingID@{d.index[d.BookingID.isna()][1] + 1}}} and press Delete",
    cf=[("@F5", '=LEFT(@F5,1)="✔"', "good"), ("@F5", '=LEFT(@F5,1)="✘"', "bad")])]

d = B("2.6.3")
_id, _am = "tDupPQ[TxnID]", "tDupPQ[Amount]"
_dupr = int(d.index[d.duplicated("TxnID")][0]) + 1
I["2.6.3"] = [LV("Which columns decide what a duplicate is?", [
    [H("Columns selected before Remove Duplicates", span=4), None, None, None, H("Rows kept"), H("Verdict", span=3)],
    [C("TxnID only", span=4), None, None, None, OUT(f"=ROUND(SUMPRODUCT(1/COUNTIF({_id},{_id})),0)", "int"),
     OUT('="✔ one row per transaction"', span=3)],
    [C("All five columns", span=4), None, None, None,
     OUT(f"=ROUND(SUMPRODUCT(1/COUNTIFS({_id},{_id},tDupPQ[DateTime],tDupPQ[DateTime],tDupPQ[Agent],tDupPQ[Agent],"
         f"tDupPQ[Type],tDupPQ[Type],{_am},{_am})),0)", "int", ans=d.drop_duplicates().shape[0]),
     OUT('=IF(@F3=@F2,"✔ same answer: the copies are exact","✘ "&(@F3-@F2)&" ID(s) with different values: investigate, do not delete")', span=3,
         ans="✔ same answer: the copies are exact")],
    [C("Agent only (the wrong key)", span=4), None, None, None, OUT("=ROUND(SUMPRODUCT(1/COUNTIF(tDupPQ[Agent],tDupPQ[Agent])),0)", "int", ans=d.Agent.nunique()),
     OUT(f'="✘ one row per agent: "&(@F2-@F4)&" real transactions lost"', span=3,
         ans=f"✘ one row per agent: {d.TxnID.nunique() - d.Agent.nunique()} real transactions lost")],
], [
    ("Read the table", f"TxnID or all columns: {d.TxnID.nunique()} rows. Agent: {d.Agent.nunique()}: the wrong key wipes out real transactions"),
    (f"Change {{Amount@{_dupr}}} (a repeated {d.TxnID[_dupr - 1]}) to 117000", "TxnID only still keeps 15 (one of the two amounts is thrown away); all columns keeps 16: ✘ a conflict"),
    ("Ask: 'Which amount does TxnID-only keep?'", "The first one it meets. When values differ it is not a duplicate: ask the agent which is right"),
    ("Remember: Power Query is case-sensitive", "tx90039 and TX90039 are different to Remove Duplicates in Power Query, the same to Excel's"),
], reset=f"Reset: {{Amount@{_dupr}}} back to {d.Amount[_dupr - 1]}",
    cf=[("@G2:@G4", '=LEFT(@G2,1)="✔"', "good"), ("@G2:@G4", '=LEFT(@G2,1)="✘"', "bad")])]

d = B("2.6.4")
_cities = ["(any)"] + sorted(d.City.unique())
I["2.6.4"] = [LV("Your clicks, written as M", [
    [SP("Status drop-down: keep"), None, None, None, IN("Late", span=2)],
    [SP("City drop-down: keep"), None, None, None, IN("(any)", span=2)],
    [None],
    [SP("Rows kept"), None, None, None,
     OUT('=IF(@F2="(any)",COUNTIF(tFlt[Status],@F1),COUNTIFS(tFlt[Status],@F1,tFlt[City],@F2))', "int"),
     L("of"), OUT("=ROWS(tFlt)", "int")],
    [SP("The step Power Query writes"), None, None, None,
     OUT('="= Table.SelectRows(#""Changed Type"", each [Status] = """&@F1&""""&IF(@F2="(any)",""," and [City] = """&@F2&"""")&")"', span=5, wrap=True)],
], [
    ("Read @F4:@F5", f"{(d.Status == 'Late').sum()} late deliveries; the M line is what Applied Steps stores"),
    ("Change @F2 to Lagos", "'and [City] = \"Lagos\"' is added: two drop-downs, one step"),
    ("Change @F1 to Failed", "Rows kept drops to the failed deliveries"),
    ("Type a new delivery under tFlt: DL-7026, today, Musa Bassey, Lagos, Late", "Rows kept goes up by one. In Power Query the same step catches it on Refresh"),
    ("In the editor: filter Status to Late, then look at the formula bar", "The same M line"),
], reset="Reset: Late in @F1, (any) in @F2; delete the new row of tFlt", dv=[("@F1", sorted(d.Status.unique())), ("@F2", _cities)],
    heights={5: 30}, cf=[("@F5", "=TRUE", "pick")])]

d = B("2.6.5")
_chs = ["Walk-in", "WhatsApp", "Email", "Call"]
_g265 = [[SP("Replace Values: find"), None, None, None, IN("WA")],
         [SP("Replace with"), None, None, None, IN("WhatsApp")],
         [None],
         [H("Channel", span=2), None, H("Tickets before"), H("Tickets after")]]
for i, c in enumerate(_chs, 5):
    _g265.append([C(c, span=2), None, OUT(f'=COUNTIF(tRep[Channel],@B{i})', "int"),
                  OUT(f'=@D{i}+IF(@B{i}=@$F$2,COUNTIF(tRep[Channel],@$F$1),0)', "int")])
_e = 4 + len(_chs)
_g265 += [[C("(the find value)", span=2), None, OUT('=COUNTIF(tRep[Channel],@F1)', "int"), OUT("=0", "int")],
          [None],
          [SP("Top channel", 2), None, OUT(f"=INDEX(@B5:@B{_e},MATCH(MAX(@D5:@D{_e}),@D5:@D{_e},0))"),
           OUT(f"=INDEX(@B5:@B{_e},MATCH(MAX(@E5:@E{_e}),@E5:@E{_e},0))")],
          [SP("The step Power Query writes", 2), None,
           OUT('="= Table.ReplaceValue(#""Changed Type"","""&@F1&""","""&@F2&""",Replacer.ReplaceValue,{""Channel""})"', span=6, wrap=True)]]
I["2.6.5"] = [LV("One replacement changes the headline", _g265, [
    ("Read 'Tickets before'", "Walk-in and WA tie at 5; WhatsApp shows only 1. The report says walk-ins lead"),
    ("Read 'Tickets after' and the top channel", "WhatsApp 6: the busiest channel all along"),
    ("Change @F1 to wa (lowercase)", "Power Query is case-sensitive: 'wa' matches nothing in the editor. Excel's COUNTIF here still finds them; check your spelling against the data"),
    ("Do it in the editor: Channel > Transform > Replace Values", "The same M line in the formula bar"),
], reset="Reset: WA in @F1, WhatsApp in @F2", heights={13: 30})]

d = B("2.6.6")
_sb = "tLoc[Submitted]"
I["2.6.6"] = [LV("Pick the locale, see what Power Query reads", [
    [SP("Locale for Submitted"), None, None, None, IN("English (United Kingdom)", span=3)],
    [SP("Locale for Fee"), None, None, None, IN("English (United Kingdom)", span=3)],
    [SP("Application row"), None, None, None, IN(1, "int")],
    [None],
    [H("", span=4), None, None, None, H("In the file"), H("Power Query reads", span=2)],
    [C("Submitted", span=4), None, None, None, OUT(f"=INDEX({_sb},@F3)"),
     OUT(f'=IF(@F1="English (United Kingdom)",TEXT(DATE(RIGHT(@F6,4),MID(@F6,4,2),LEFT(@F6,2)),"d mmm yyyy"),'
         f'IF(VALUE(LEFT(@F6,2))>12,"Error",TEXT(DATE(RIGHT(@F6,4),LEFT(@F6,2),MID(@F6,4,2)),"d mmm yyyy")))', span=2)],
    [C("Fee", span=4), None, None, None, OUT("=INDEX(tLoc[Fee],@F3)"),
     OUT('=IF(@F2="English (United Kingdom)",VALUE(SUBSTITUTE(@F7,",","")),VALUE(SUBSTITUTE(@F7,",",".")))', "#,##0.###", span=2)],
    [None],
    [SP("Whole column: dates that Error"), None, None, None, OUT(f'=IF(@F1="English (United Kingdom)",0,SUMPRODUCT(--(--LEFT({_sb},2)>12)))', "int")],
    [SP("Whole column: dates silently wrong"), None, None, None,
     OUT(f'=IF(@F1="English (United Kingdom)",0,SUMPRODUCT(--(--LEFT({_sb},2)<=12),--(LEFT({_sb},2)<>MID({_sb},4,2))))', "int")],
    [SP("Total fees"), None, None, None,
     OUT('=IF(@F2="English (United Kingdom)",SUMPRODUCT(--SUBSTITUTE(tLoc[Fee],",","")),SUMPRODUCT(--SUBSTITUTE(tLoc[Fee],",",".")))', "naira2")],
], [
    ("Read rows 6-7 with UK settings", f"{d.Submitted[0]} is 4 Feb 2025; '{d.Fee[0]}' is 12,000"),
    ("Change @F1 to English (United States)", "4 Feb becomes 2 Apr. Read @F9:@F10: some dates Error, the rest are silently wrong"),
    ("Change @F2 to German (Germany)", "'12,000' becomes 12: the comma is a decimal point there. Total fees collapse"),
    ("Do it in the editor: Submitted icon > Using Locale… > Date, English (United Kingdom)", "Every date right, whatever the PC's own setting"),
], reset="Reset: English (United Kingdom) in @F1 and @F2; 1 in @F3",
    dv=[("@F1:@F2", ["English (United Kingdom)", "English (United States)", "German (Germany)"]),
        ("@F3", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": len(d)})],
    cf=[("@G6:@G7", '=OR(@$F$1<>"English (United Kingdom)",@$F$2<>"English (United Kingdom)")', "bad"), ("@F9:@F10", "=@F9>0", "bad")])]

d = B("2.6.7")
_lc = '@F3'
_n = f'(LEN({_lc})-LEN(SUBSTITUTE({_lc},",","")))'
_p1 = f'IFERROR(FIND(",",{_lc}),LEN({_lc})+1)'
_p2 = f'IFERROR(FIND(",",{_lc},{_p1}+1),LEN({_lc})+1)'
_pl = f'IFERROR(FIND("¦",SUBSTITUTE({_lc},",","¦",{_n})),LEN({_lc})+1)'
I["2.6.7"] = [LV("Split by delimiter: what happens to a third part?", [
    [SP("Store row"), None, None, None, IN(1, "int")],
    [SP("Or type a location"), None, None, None, IN(None, span=3)],
    [SP("Text being split"), None, None, None, OUT('=IF(@F2<>"",@F2,INDEX(tSplit[Location],@F1))', span=3)],
    [SP("Split at"), None, None, None, IN("Each occurrence", span=3)],
    [None],
    [H("", span=4), None, None, None, H("Location.1"), H("Location.2", span=2), None, H("Lost")],
    [C("Result (Location.2 then Format > Trim)", span=4), None, None, None,
     OUT(f'=IF(@F4="Right-most delimiter",TRIM(LEFT({_lc},{_pl}-1)),TRIM(LEFT({_lc},{_p1}-1)))'),
     OUT(f'=IF(@F4="Right-most delimiter",TRIM(MID({_lc},{_pl}+1,99)),TRIM(MID({_lc},{_p1}+1,{_p2}-{_p1}-1)))', span=2), None,
     OUT(f'=IF(@F4="Right-most delimiter","",TRIM(MID({_lc},{_p2}+1,99)))')],
], [
    ("Read row 7 for store 1", f"{d.Location[0].split(',')[0]} | {d.Location[0].split(',')[1].strip()}: two columns, made when the step was recorded"),
    ("Type 12 Allen Avenue, Ikeja, Lagos in @F2", "'Lagos' lands in Lost: Power Query wrote the step for exactly 2 columns and silently drops the rest"),
    ("Change @F4 to Right-most delimiter", "12 Allen Avenue, Ikeja | Lagos: the state is always the part after the LAST comma"),
    ("Do it in the editor: Split Column > By Delimiter > Comma > Right-most delimiter", "Then look at the M: it lists the column names it creates"),
], reset="Reset: 1 in @F1; delete @F2; Each occurrence in @F4",
    dv=[("@F1", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": len(d)}), ("@F4", ["Each occurrence", "Right-most delimiter"])],
    cf=[("@I7", '=@I7<>""', "bad")])]

d = B("2.6.8")
I["2.6.8"] = [LV("Merge Columns or a custom & formula?", [
    [SP("Student row"), None, None, None, IN(1, "int")],
    [SP("Order"), None, None, None, IN("FirstName Surname", span=2)],
    [SP("Separator"), None, None, None, IN("Space", span=2)],
    [None],
    [SP("FirstName / Surname"), None, None, None, OUT("=INDEX(tMergeCol[FirstName],@F1)"), OUT("=INDEX(tMergeCol[Surname],@F1)")],
    [SP("Merge Columns gives (skips an empty part)"), None, None, None,
     OUT('=IF(@F5="",@G5,IF(@G5="",@F5,IF(@F2="FirstName Surname",@F5&IF(@F3="Space"," ",", ")&@G5,@G5&IF(@F3="Space"," ",", ")&@F5)))', span=3)],
    [SP("Custom column [FirstName] & \" \" & [Surname]"), None, None, None,
     OUT('=IF(OR(@F5="",@G5=""),"null",@F5&" "&@G5)', span=3)],
], [
    ("Read rows 5-7", f"{d.FirstName[0]} {d.Surname[0]} either way"),
    ("Change @F2 to Surname, FirstName and @F3 to Comma", f"{d.Surname[0]}, {d.FirstName[0]}: the order you Ctrl+click the columns is the order they merge"),
    ("Delete the Surname of row 1 in tMergeCol ({Surname@1})", "Merge Columns gives just the first name; the & formula gives null: one missing part blanks the whole name"),
    ("Ask: 'When would you use Add Column > Merge Columns instead of Transform?'", "When you still need FirstName and Surname afterwards: Transform replaces them"),
], reset=f"Reset: Ctrl+Z (or type {d.Surname[0]} in {{Surname@1}}); 1, FirstName Surname, Space in @F1:@F3",
    dv=[("@F1", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": len(d)}), ("@F2", ["FirstName Surname", "Surname, FirstName"]),
        ("@F3", ["Space", "Comma"])],
    cf=[("@F7", '=@F7="null"', "bad")])]

d = B("2.6.9")
_x = "INDEX(tTrimPQ[Name],@F1)"
_a = f'IF(@F2="Yes",{_pqtrim(_x)},{_x})'
_b = f'IF(@F3="Yes",SUBSTITUTE({_a},"  "," "),{_a})'
_c = f'IF(@F4="Yes",PROPER({_b}),{_b})'
I["2.6.9"] = [LV("Power Query's Trim is not Excel's TRIM", [
    [SP("Name row"), None, None, None, IN(2, "int")],
    [SP("Step: Format > Trim"), None, None, None, IN("Yes")],
    [SP("Step: Replace '  ' with ' '"), None, None, None, IN("No")],
    [SP("Step: Capitalize Each Word"), None, None, None, IN("Yes")],
    [None],
    [SP("Raw (· = space)"), None, None, None, OUT(f"={_vz(_x)}", span=3)],
    [SP("After the steps (· = space)"), None, None, None, OUT(f"={_vz(_c)}", span=3)],
    [SP("Excel's =PROPER(TRIM()) for comparison"), None, None, None, OUT(f"={_vz(f'PROPER(TRIM({_x}))')}", span=3)],
    [SP("Match?"), None, None, None, CHK(f'=IF({_c}=PROPER(TRIM({_x})),"✔ clean","✘ a double space is still inside")')],
], [
    ("Row 2 is BABATUNDE··adeyemi. Read rows 6-8", "Power Query's Trim removes spaces at the ends only: the double space in the middle stays. Excel's TRIM squeezes it"),
    ("Set @F3 to Yes", "✔: the extra Replace Values step finishes the job (run it twice for triple spaces)"),
    ("Change @F1 to 1 and 5", "Outer spaces go with Trim; inner doubles need Replace"),
    ("Set @F2 to No", "Spaces at both ends come back: each step does one job"),
], reset="Reset: 2, Yes, No, Yes in @F1:@F4",
    dv=[("@F1", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": len(d)}), ("@F2:@F4", ["Yes", "No"])],
    cf=[("@F9", '=LEFT(@F9,1)="✔"', "good"), ("@F9", '=LEFT(@F9,1)="✘"', "bad")])]

d = B("2.6.10")
_oc = '@F3'
_how = ["Text Before Delimiter -", "Text After Delimiter - (last)", "Text Between Delimiters - and -", "First Characters: 3"]
I["2.6.10"] = [LV("Extract: robust or fragile?", [
    [SP("Order row"), None, None, None, IN(1, "int")],
    [SP("Or type a code"), None, None, None, IN(None, span=2)],
    [SP("OrderCode"), None, None, None, OUT('=IF(@F2<>"",@F2,INDEX(tExt[OrderCode],@F1))', span=2)],
    [SP("Extract"), None, None, None, IN(_how[0], span=3)],
    [None],
    [SP("Result"), None, None, None,
     OUT(f'=IF(@F4="{_how[0]}",LEFT({_oc},FIND("-",{_oc})-1),IF(@F4="{_how[1]}",MID({_oc},FIND("¦",SUBSTITUTE({_oc},"-","¦",LEN({_oc})-LEN(SUBSTITUTE({_oc},"-",""))))+1,99),'
         f'IF(@F4="{_how[2]}",MID({_oc},FIND("-",{_oc})+1,FIND("-",{_oc},FIND("-",{_oc})+1)-FIND("-",{_oc})-1),LEFT({_oc},3))))', span=2)],
    [SP("City code (Text Before Delimiter) for comparison"), None, None, None, OUT(f'=LEFT({_oc},FIND("-",{_oc})-1)', span=2)],
], [
    ("Read @F6 for row 1", f"{d.OrderCode[0].split('-')[0]}: the text before the first dash"),
    ("Step @F4 through the four choices", "City, number, year, and the first 3 characters"),
    ("Pick First Characters: 3 and type PH-2025-1099 in @F2", "'PH-': a 2-letter code breaks the fixed-length rule; Text Before Delimiter still gives PH"),
    ("Do it in the editor: Add Column > Extract > Text Before Delimiter", "A new column; OrderCode itself is kept"),
], reset=f"Reset: 1 in @F1; delete @F2; {_how[0]} in @F4",
    dv=[("@F1", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": len(d)}), ("@F4", _how)],
    cf=[("@F6", "=@F6<>@F7", "pick")])]


d = B("2.6.11")
_tt = "tCond[Total]"
I["2.6.11"] = [LV("Conditional Column: thresholds and rule order", [
    [SP("Distinction from"), None, None, None, IN(70, "int")],
    [SP("Pass from"), None, None, None, IN(50, "int")],
    [SP("Rule order in the dialog"), None, None, None, IN("Distinction first", span=2)],
    [None],
    [H("Result", span=4), None, None, None, H("Students")],
    [C("Distinction", span=4), None, None, None, OUT(f'=IF(@F3="Distinction first",COUNTIF({_tt},">="&@F1),0)', "int")],
    [C("Pass", span=4), None, None, None, OUT(f'=COUNTIF({_tt},">="&@F2)-@F6', "int")],
    [C("Fail", span=4), None, None, None, OUT(f'=COUNTIF({_tt},"<"&@F2)', "int")],
    [None],
    [SP("The step Power Query writes"), None, None, None,
     OUT('=IF(@F3="Distinction first","if [Total] >= "&@F1&" then ""Distinction"" else if [Total] >= "&@F2&" then ""Pass"" else ""Fail""",'
         '"if [Total] >= "&@F2&" then ""Pass"" else if [Total] >= "&@F1&" then ""Distinction"" else ""Fail""")', span=5, wrap=True)],
], [
    ("Read the counts", f"{(d.Total >= 70).sum()} Distinction, {((d.Total >= 50) & (d.Total < 70)).sum()} Pass, {(d.Total < 50).sum()} Fail"),
    ("Change @F3 to Pass first", "Distinction drops to 0: a 73 is already 'Pass' at the first rule, so the second rule is never reached"),
    ("Back to Distinction first. Change @F1 to 65", "The senate's new rule moves students at once; in Power Query, edit the step and Refresh"),
    ("Do it in the editor: Add Column > Conditional Column", "The same if … else if … line in the formula bar"),
], reset="Reset: 70, 50, Distinction first in @F1:@F3", dv=[("@F3", ["Distinction first", "Pass first"])],
    heights={10: 30}, cf=[("@F6", "=@F6=0", "bad")])]

d = B("2.6.12")
_v = ["[Qty] * [UnitPrice] * (1 - [Discount])", "[Qty] * [UnitPrice] * 1 - [Discount]", "[Qty] * [UnitPrice] - [Discount]"]
_q, _u, _ds = "tCust[Qty]", "tCust[UnitPrice]", "tCust[Discount]"
_right = float((d.Qty * d.UnitPrice * (1 - d.Discount)).sum())
I["2.6.12"] = [LV("Custom Column: one bracket, a different answer", [
    [SP("Formula typed in the dialog"), None, None, None, IN(_v[0], span=4)],
    [None],
    [SP("Total Sales from that formula"), None, None, None,
     OUT(f'=IF(@F1="{_v[0]}",SUMPRODUCT({_q},{_u},1-{_ds}),SUMPRODUCT({_q},{_u})-SUM({_ds}))', "naira")],
    [SP("Correct total"), None, None, None, TY(_right, "naira")],
    [SP("Check"), None, None, None, OUT('=IF(ROUND(@F3-@F4,0)=0,"✔","✘ off by "&TEXT(@F4-@F3,"₦#,##0")&": the discount was subtracted, not applied")', span=4)],
    [SP("Rows that would return null (blank Discount)"), None, None, None, OUT(f"=COUNTBLANK({_ds})", "int")],
], [
    ("Read @F3:@F5", f"₦{_right:,.0f}: the brackets apply the discount before multiplying"),
    ("Change @F1 to the second formula", "Without brackets M does Qty × Price × 1, then subtracts 0.05: the discount almost vanishes and the total still looks plausible"),
    ("Back to the first. Delete one Discount in tCust (e.g. {Discount@3})", "@F6 = 1: in Power Query null × anything = null. Fix: if [Discount] = null then 0 else [Discount]"),
    ("Do it in the editor: Add Column > Custom Column", "Type the formula; a green tick means the syntax is valid, not that the maths is right"),
], reset=f"Reset: the first formula in @F1; Ctrl+Z (or retype {d.Discount[2]} in {{Discount@3}})", dv=[("@F1", _v[:2])],
    cf=[("@F5", '=LEFT(@F5,1)="✔"', "good"), ("@F5", '=LEFT(@F5,1)="✘"', "bad"), ("@F6", "=@F6>0", "bad")])]

d = B("2.6.13")
_g2613 = [[SP("Index starts at"), None, None, None, IN(1, "int")],
          [SP("Agents sharing the tickets"), None, None, None, IN(3, "int")],
          [None],
          [H("TicketID", span=2), None, H("Index"), H("Modulo"), H("Agent")]]
for i in range(1, len(d) + 1):
    r = len(_g2613) + 1
    _g2613.append([OUT(f"=INDEX(tIdx[TicketID],{i})", span=2), None, OUT(f"=@$F$1+{i - 1}", "int"),
                   OUT(f"=MOD(@D{r},@$F$2)", "int"), OUT(f'="Agent "&(@E{r}+1)')])
_a0, _a1 = 5, 4 + len(d)
_g2613 += [[None], [SP("Tickets per agent", 3), None, None, OUT(f'=COUNTIF(@F{_a0}:@F{_a1},"Agent 1")&" / "&COUNTIF(@F{_a0}:@F{_a1},"Agent 2")&" / "&COUNTIF(@F{_a0}:@F{_a1},"Agent 3")', span=3)]]
I["2.6.13"] = [LV("Index + Modulo: share tickets fairly", _g2613, [
    ("Read the grid", "Index 1-12, then Modulo 3 gives 1, 2, 0, 1, 2, 0 …: each agent gets every third ticket"),
    ("Change @F1 to 0", "Index 0-11 and Modulo now starts the cycle at 0: the first ticket moves from Agent 2 to Agent 1. Start the Index at 0 when Modulo should begin the cycle"),
    ("Change @F2 to 4", "Four agents: Agent 4 appears and each handles 3 tickets"),
    ("Do it in the editor: Add Column > Index Column > From 1, then select Index > Add Column > Standard > Modulo 3", "The same Modulo column as @E5:@E16"),
], reset="Reset: 1 in @F1; 3 in @F2", dv=[("@F1", [0, 1]), ("@F2", [2, 3, 4])])]

d = B("2.6.14")
_cats = list(d.Category.unique())
_stores = sorted(d.Store.unique())
_ca = "{" + ",".join(f'"{c}"' for c in sorted(_cats)) + "}"
_sa = "{" + ",".join(f'"{c}"' for c in _stores) + "}"
_g2614 = [[SP("Group by"), None, None, None, IN("Category", span=2)],
          [SP("New column: operation on Sales"), None, None, None, IN("Sum", span=2)],
          [None],
          [H("Group", span=3), None, None, H("Value", span=2)]]
for i in range(1, len(_stores) + 1):
    r = len(_g2614) + 1
    key = f'IF(@$F$1="Category",IFERROR(INDEX({_ca},{i}),""),INDEX({_sa},{i}))'
    col = 'IF(@$F$1="Category",tGrp[Category],tGrp[Store])'
    _g2614.append([OUT(f"={key}", span=3), None, None,
                   OUT(f'=IF(@B{r}="","",IF(@$F$2="Sum",SUMIF({col},@B{r},tGrp[Sales]),IF(@$F$2="Average",AVERAGEIF({col},@B{r},tGrp[Sales]),'
                       f'IF(@$F$2="Count Rows",COUNTIF({col},@B{r}),MAXIFS(tGrp[Sales],{col},@B{r})))))', "#,##0", span=2)])
_g0, _g1 = 5, 4 + len(_stores)
_g2614 += [[None], [SP("Rows out (from 40 in)", 3), None, None, OUT(f'=COUNTIF(@B{_g0}:@B{_g1},"?*")', "int")]]
I["2.6.14"] = [LV("A live Group By", _g2614, [
    ("Read the output", f"40 orders in, {len(_cats)} rows out: one per category"),
    ("Change @F2 to Count Rows, then Average, then Max", "The same groups, a different question each time"),
    ("Change @F1 to Store", f"{len(_stores)} rows: the second table in this topic"),
    ("Do it in the editor: Transform > Group By > Advanced", "Add Total_Sales (Sum) AND Orders (Count Rows) in one step"),
], reset="Reset: Category in @F1; Sum in @F2", dv=[("@F1", ["Category", "Store"]), ("@F2", ["Sum", "Average", "Count Rows", "Max"])],
    cf=[(f"@E{_g0}:@E{_g1}", f'=AND(@E{_g0}<>"",@E{_g0}=MAX(@E${_g0}:@E${_g1}))', "good")])]

d = B("2.6.15")
_mo15 = [c for c in d.columns if c != "City"]
_kn = d[d.City == "Kano"].iloc[0]
I["2.6.15"] = [LV("Wide or tidy: answer the question", [
    [SP("City"), None, None, None, IN("Lagos")],
    [SP("Month"), None, None, None, IN("Jun")],
    [None],
    [SP("Rainfall that month (two-way lookup on the wide table)"), None, None, None,
     OUT('=INDEX(tUnp,MATCH(@F1,tUnp[City],0),MATCH(@F2,{' + ",".join(f'"{c}"' for c in d.columns) + '},0))', "int")],
    [SP("Total for the year"), None, None, None, OUT("=SUMPRODUCT((tUnp[City]=@F1)*tUnp[[Jan]:[Dec]])", "int")],
    [SP("Wettest month"), None, None, None,
     OUT('=INDEX({' + ",".join(f'"{c}"' for c in _mo15) + '},MATCH(MAX(INDEX(tUnp[[Jan]:[Dec]],MATCH(@F1,tUnp[City],0),0)),INDEX(tUnp[[Jan]:[Dec]],MATCH(@F1,tUnp[City],0),0),0))')],
    [None],
    [SP("Tidy rows after Unpivot Other Columns"), None, None, None, OUT('=ROWS(tUnp)*12&" rows: City | Month | RainfallMm"', span=3)],
    [SP("The same answer from the tidy table"), None, None, None, OUT('="SUMIFS(RainfallMm, City, """&@F1&""", Month, """&@F2&""")"', span=4)],
], [
    ("Read @F4:@F6", "On the wide table each answer needs a different shape of formula"),
    ("Read @F9", "On the tidy table every question is one SUMIFS or one PivotTable drag"),
    ("Change @F1 to Kano and @F2 to Aug", f"Aug is Kano's wettest month ({_kn.Aug} mm); Jun-Sep carry {_kn[['Jun', 'Jul', 'Aug', 'Sep']].sum()} of its {_kn[_mo15].sum()} mm"),
    ("Type a fifth city under tUnp (e.g. Enugu with 12 numbers)", f"Tidy rows go from {len(d) * 12} to {len(d) * 12 + 12}: Unpivot Other Columns takes any new city on Refresh"),
], reset="Reset: Lagos, Jun in @F1:@F2; delete any row you added to tUnp", dv=[("@F1", list(d.City)), ("@F2", _mo15)])]

d = B("2.6.16")
_wards = [w for w in d.Ward if isinstance(w, str)]
_g2616 = [[H("Ward", span=2), None, H("Patients before Fill Down"), H("After Fill Down"), H("Average LOS after", span=2), None, H("First row")]]
for i, w in enumerate(_wards, 2):
    nxt = f"MIN(@H{i + 1}:@H{len(_wards) + 1},ROWS(tFill)+1)" if i < len(_wards) + 1 else "ROWS(tFill)+1"
    _g2616.append([C(w, span=2), None, OUT(f'=COUNTIF(tFill[Ward],@B{i})', "int"),
                   OUT(f"=IF(@D{i}=0,0,{nxt}-@H{i})", "int"),
                   OUT(f'=IFERROR(SUMPRODUCT((ROW(tFill[LOS])-MIN(ROW(tFill[LOS]))+1>=@H{i})*(ROW(tFill[LOS])-MIN(ROW(tFill[LOS]))+1<@H{i}+@E{i}),tFill[LOS])/@E{i},"—")', "0.0", span=2), None,
                   OUT(f'=IFERROR(MATCH(@B{i},tFill[Ward],0),ROWS(tFill)+1)', "int")])
_nw = len(_wards) + 1
_g2616 += [[C("(blank)", span=2), None, OUT('=COUNTBLANK(tFill[Ward])', "int"), OUT("=ROWS(tFill)-SUM(@E2:@E" + str(_nw) + ")", "int")]]
_avg = d.copy()
_avg["W"] = _avg.Ward.ffill()
I["2.6.16"] = [LV("Fill Down: who belongs to which ward?", _g2616, [
    ("Read 'before'", "Only the first patient of each ward is counted; the rest are blank"),
    ("Read 'after'", f"Every patient has a ward: {', '.join(f'{w} {int((_avg.W == w).sum())}' for w in _wards)}"),
    (f"Delete the ward name {_wards[2]} in tFill (its first patient)", f"{_wards[1]} jumps to {int((_avg.W == _wards[1]).sum() + (_avg.W == _wards[2]).sum())} patients and its average LOS rises: Fill Down copies whatever is above, so the {_wards[2]} patients become {_wards[1]}"),
    ("Do it in the editor: select Ward > Transform > Fill > Down", "null becomes the ward above"),
], reset=f"Reset: Ctrl+Z (or retype {_wards[2]})", hide=[], cf=[("@E2:@E" + str(_nw), "=@E2>@D2", "good")])]

d = B("2.6.17")
_y = "tSortPQ[YieldTonnes]"
_g2617 = [[SP("Keep top rows"), None, None, None, IN(5, "int")],
          [SP("Step order"), None, None, None, IN("Sort, then Keep Top Rows", span=3)],
          [None],
          [H("#"), H("FarmID"), H("Crop", span=2), None, H("YieldTonnes")]]
for k in range(1, 9):
    r = len(_g2617) + 1
    val = (f'IF(@$F$2="Sort, then Keep Top Rows",LARGE({_y},{k}),LARGE(INDEX({_y},1):INDEX({_y},@$F$1),{k}))')
    _top = d.sort_values("YieldTonnes", ascending=False).iloc[k - 1]
    _x = [dict(ans="")] * 3 if k > 5 else [dict(ans=_top.FarmID), dict(ans=_top.Crop), dict(ans=float(_top.YieldTonnes))]
    _g2617.append([C(k, "int"), OUT(f'=IF({k}>@$F$1,"",INDEX(tSortPQ[FarmID],MATCH(@F{r},{_y},0)))', **_x[0]),
                   OUT(f'=IF({k}>@$F$1,"",INDEX(tSortPQ[Crop],MATCH(@F{r},{_y},0)))', span=2, **_x[1]), None,
                   OUT(f'=IF({k}>@$F$1,"",{val})', "0.0", **_x[2])])
I["2.6.17"] = [LV("Sort first, or keep first?", _g2617, [
    ("Read the list", f"Top 5 by yield: {', '.join(d.sort_values('YieldTonnes', ascending=False).FarmID.head(5))}"),
    ("Change @F2 to 'Keep Top Rows, then Sort'", f"{', '.join(d.FarmID.head(5))} sorted: just the first five farms in the file. The order of steps changed the answer"),
    ("Change @F1 to 3, then 8", "Keep Top Rows takes a number; the list follows"),
    ("Do it in the editor: YieldTonnes ▾ > Sort Descending, then Home > Keep Rows > Keep Top Rows > 5", "Drag the Keep step above the Sort step in Applied Steps to see the wrong answer"),
], reset="Reset: 5 in @F1; Sort, then Keep Top Rows in @F2",
    dv=[("@F1", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": 8}), ("@F2", ["Sort, then Keep Top Rows", "Keep Top Rows, then Sort"])],
    cf=[("@B5:@F12", '=@$F$2<>"Sort, then Keep Top Rows"', "bad")])]

d = B("2.6.18")
_ren = [("kwh_used", "kWh"), ("amt_due", "Bill"), ("meter_no", "MeterNo"), ("disco", "Disco"), ("tariff_band", "Band")]
_g2618 = [[H("System name", span=2), None, H("Class's new name", span=2), None, H("Check", span=3)]]
for i, (o, _) in enumerate(_ren, 2):
    _g2618.append([C(o, span=2), None, IN(None, span=2), None,
                   OUT(f'=IF(@D{i}="","",IF(COUNTIF(@D$2:@D${len(_ren) + 1},@D{i})>1,"✘ duplicate name",IF(ISNUMBER(FIND("_",@D{i})),"✘ no underscores",'
                       f'IF(LEN(@D{i})>12,"✘ keep it under 13 characters",IF(ISNUMBER(FIND(" ",@D{i})),"✘ no spaces: formulas get harder","✔ clear")))))', wrap=False, ans="")])
_n18 = len(_ren) + 1
_g2618 += [[None], [SP("Next month the export spells meter_no as MeterNumber?", 4), None, None, None, IN("No")],
           [SP("Refresh", 4), None, None, None,
            OUT(f'=IF(@F{_n18 + 2}="Yes","✘ Expression.Error: The column \'meter_no\' of the table wasn\'t found.","✔ Renamed Columns step runs")', span=4)]]
I["2.6.18"] = [LV("Name the columns, then break the rename", _g2618, [
    ("The class proposes a name for each system column in column D", "Each is checked: no underscores, no spaces, short and unique"),
    (f"Suggested set: {', '.join(n for _, n in _ren)}", "Short, readable, no spaces to fight in formulas"),
    (f"Set @F{_n18 + 2} to Yes", "✘: the Renamed Columns step looks for the OLD name. A renamed source breaks the query"),
    ("Do it for real: load tRen, rename in the editor, Close & Load; then rename meter_no in tRen itself and Refresh All", "The same error. Ctrl+Z the header and Refresh again"),
], reset=f"Reset: select @D2:@D{_n18} and press Delete; No in @F{_n18 + 2}", dv=[(f"@F{_n18 + 2}", ["Yes", "No"])],
    cf=[(f"@F2:@F{_n18}", '=LEFT(@F2,1)="✔"', "good"), (f"@F2:@F{_n18}", '=LEFT(@F2,1)="✘"', "bad"),
        (f"@F{_n18 + 3}", f'=LEFT(@F{_n18 + 3},1)="✘"', "bad")])]

d = B("2.6.19")
_steps = ["Source", "Trimmed Text", "Replaced Value (double spaces)", "Capitalized Each Word"]
_g2619 = [[SP("Click a step in Applied Steps"), None, None, None, IN(_steps[-1], span=3)],
          [None],
          [H("Customer (· = space)", span=3), None, None, H("City (· = space)", span=3)]]
for i in range(1, len(d) + 1):
    cells = []
    for col in ("Customer", "City"):
        x = f"INDEX(tSteps[{col}],{i})"
        a = _pqtrim(x)
        b = f'SUBSTITUTE({a},"  "," ")'
        f = (f'=SUBSTITUTE(IF(@$F$1="{_steps[0]}",{x},IF(@$F$1="{_steps[1]}",{a},IF(@$F$1="{_steps[2]}",{b},PROPER({b})))),'
             f'" ","·")')
        cells += [OUT(f, span=3), None, None]
    _g2619.append(cells)
I["2.6.19"] = [LV("Time travel through Applied Steps", _g2619, [
    ("Read the grid at the last step", "Clean names and cities"),
    ("Change @F1 to Source", "The data exactly as it arrived: the source is never changed"),
    ("Step @F1 forward one step at a time", "Each step shows its own effect: outer spaces go, then the doubles, then the capitals"),
    ("In the editor: click each step in Applied Steps; right-click the last > Rename", "The same time travel, with names that explain the steps"),
], reset=f"Reset: {_steps[-1]} in @F1", dv=[("@F1", _steps)])]

d = B("2.6.20")
_lr = "ROWS(tRefresh)"
I["2.6.20"] = [LV("New row in, clean row out", [
    [SP("Rows in the source tRefresh"), None, None, None, OUT(f"={_lr}", "int")],
    [SP("Rows in your loaded query"), None, None, None, IN(None, "int")],
    [SP("Status"), None, None, None,
     OUT('=IF(@F2="","",IF(@F2=@F1,"✔ up to date","✘ "&(@F1-@F2)&" new row(s) waiting: Refresh All"))', span=4)],
    [None],
    [SP("Last source row as typed (· = space)"), None, None, None,
     OUT(f'=SUBSTITUTE(INDEX(tRefresh[Customer],{_lr})," ","·")&"   |   "&SUBSTITUTE(INDEX(tRefresh[City],{_lr})," ","·")', span=4)],
    [SP("How the query will show it"), None, None, None,
     OUT(f'=PROPER(SUBSTITUTE({_pqtrim(f"INDEX(tRefresh[Customer],{_lr})")},"  "," "))&" | "&PROPER({_pqtrim(f"INDEX(tRefresh[City],{_lr})")})', span=4)],
], [
    ("Build the 2.6.19 steps on tRefresh and Close & Load", f"A clean table of {len(d)} rows on a new sheet"),
    ("Type that row count in @F2 (or =ROWS( and click the loaded table))", "✔ up to date"),
    ("Type '  ifeoma OBI' and 'enugu ' in the row under tRefresh", "@F1 goes up, @F5 shows the mess, @F6 previews the clean result; @F3 says ✘ 1 new row waiting"),
    ("Data > Refresh All", "Ifeoma Obi | Enugu appears on the loaded sheet, already clean. Update @F2: ✔"),
], reset="Reset: delete @F2 first, then the new tRefresh row (right-click > Delete > Table Rows), then the loaded sheet and its query",
    cf=[("@F3", '=LEFT(@F3,1)="✔"', "good"), ("@F3", '=LEFT(@F3,1)="✘"', "bad")])]


# ---------------------------------------------------------------- 2.7
d = B("2.7.1")
_cols271 = ["Name", "State", "Phone", "Dept"]
_raw = ("CHOOSE(MATCH(@F2,{" + ",".join(f'"{c}"' for c in _cols271) + "},0),"
        + ",".join(f"INDEX({{{c}:}},@F1)" for c in _cols271) + ")")
_stray = "+".join(f'(@F2="{c}")*SUMPRODUCT(--(LEN({{{c}:}})<>LEN(TRIM({{{c}:}}))))' for c in _cols271)
_ns = {c: int(sum(len(x) != len(" ".join(x.split())) for x in d[c])) for c in _cols271}
I["2.7.1"] = [LV("One cell, one formula, instant result", [
    [SP("Row in the export"), None, None, None, IN(1, "int")],
    [SP("Column"), None, None, None, IN("State", span=2)],
    [None],
    [SP("As typed (· = space)"), None, None, None, OUT(f'=SUBSTITUTE({_raw}," ","·")', span=4)],
    [SP("The formula you would type"), None, None, None,
     OUT('=IF(@F2="Phone","=SUBSTITUTE(SUBSTITUTE(TRIM(cell),""-"",""""),"" "","""")","=PROPER(TRIM(cell))")', span=4)],
    [SP("Result"), None, None, None,
     OUT(f'=IF(@F2="Phone",SUBSTITUTE(SUBSTITUTE(TRIM({_raw}),"-","")," ",""),PROPER(TRIM({_raw})))', span=4)],
    [None],
    [SP(f"Cells in this column with stray spaces (of {len(d)})"), None, None, None, OUT(f"={_stray}", "int")],
], [
    ("Read @F4:@F6", f"'{d.State[0]}' becomes '{' '.join(d.State[0].split()).title()}': one formula, visible in the formula bar"),
    ("Change @F2 to Phone, then @F1 to 3", f"{d.Phone[2]} becomes {d.Phone[2].replace('-', '').replace(' ', '')}: the leading 0 survives because the result is text"),
    ("Change @F2 back to State. Type '   KANO  ' over {State@1} in the export", "@F6 updates the moment you press Enter: no Refresh. That speed is Excel's strength for a one-off fix"),
    ("Ask: what happens when next month's export arrives?", "Every formula is pasted, filled down and pasted as values again: fine once, costly every month (2.7.3)"),
], reset=f"Reset: 1, State in @F1:@F2; Ctrl+Z on {{State@1}} (or retype it as lagos with a trailing space)",
    dv=[("@F1", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": len(d)}), ("@F2", _cols271)])]

d = B("2.7.2")
I["2.7.2"] = [LV("Workload what-if: who does the repeat work?", [
    [SP("Rows in each file"), None, None, None, IN(len(d), "#,##0")],
    [SP("Files each month"), None, None, None, IN(1, "int")],
    [SP("Columns to clean"), None, None, None, IN(2, "int")],
    [None],
    [H("", span=4), None, None, None, H("Excel formulas"), H("Power Query", span=2)],
    [C("Formula cells to fill each month", span=4), None, None, None, OUT("=@F1*@F2*@F3", "#,##0"), OUT("=0", "int", span=2)],
    [C("Steps you build", span=4), None, None, None, OUT("=@F3", "int"), OUT('=2+(@F2>1)', "int", span=2)],
    [C("Clicks each month (paste, fill down per column, paste values, delete helpers)", span=4), None, None, None,
     OUT("=@F2*(3+@F3)", "#,##0"), OUT("=1", "int", span=2)],
    [C("Helper columns left in the sheet", span=4), None, None, None, OUT("=@F3", "int"), OUT("=0", "int", span=2)],
], [
    ("Read the table", f"{len(d)} rows, 1 file: Excel needs {len(d) * 2} formula cells and 5 clicks; Power Query 1 click (Refresh)"),
    ("Change @F1 to 5000", "10,000 formula cells for Excel; Power Query is unchanged: the steps do not care how many rows come in"),
    ("Change @F2 to 36 (one file per branch)", "180 clicks for Excel; Power Query adds one step (From Folder) and still needs 1 click"),
    ("Do it in the editor on tAuto: Trim > Capitalize Each Word > Close & Load. Then type '  ngozi EZE ' under tAuto > Refresh All",
     "Ngozi Eze appears clean: no formula was extended"),
], reset="Reset: delete the new tAuto row, the loaded sheet and its query; 8, 1, 2 in @F1:@F3".replace("8,", f"{len(d)},"),
    heights={8: 30})]

d = B("2.7.3")
import math as _m


def _be(man, build, ref):
    return "never" if man <= ref else math_ceil(build / (man - ref))


def math_ceil(x):
    return int(_m.ceil(x - 1e-9))


_g273 = [[SP("Manual cleaning, minutes each month"), None, None, None, IN(20, "int")],
         [SP("Power Query: minutes to build once"), None, None, None, IN(45, "int")],
         [SP("Power Query: minutes to refresh each month"), None, None, None, IN(1, "int")],
         [SP("The class's guess: Power Query is cheaper from month"), None, None, None, IN(None, "int")],
         [None],
         [SP("Break-even month"), None, None, None, OUT('=IF(@F1<=@F3,"never",ROUNDUP(@F2/(@F1-@F3),0))', "int")],
         [SP("Guess"), None, None, None, OUT('=IF(@F4="","",IF(@F4=@F6,"✔ spot on",IF(ISNUMBER(@F6),"✘ off by "&ABS(@F4-@F6)&" month(s)","✘ it never pays back")))', span=3, ans="")],
         [SP("Hours saved in the first year"), None, None, None, OUT("=ROUND((12*@F1-(@F2+12*@F3))/60,1)", "0.0")],
         [None],
         [H("Month"), H("Manual (total min)", span=2), None, H("Power Query (total min)", span=2), None, H("Cheaper")]]
for mth in range(1, 13):
    r = len(_g273) + 1
    _g273.append([C(mth, "int"), OUT(f"=@$F$1*@B{r}", "int", span=2), None, OUT(f"=@$F$2+@$F$3*@B{r}", "int", span=2), None,
                  OUT(f'=IF(@C{r}>@E{r},"Power Query",IF(@C{r}=@E{r},"tie","Excel"))')])
I["2.7.3"] = [LV("Predict the break-even, then change the job", _g273, [
    ("Before anything else, the class guesses the month Power Query becomes cheaper; type it in @F4", "@F7 marks the guess"),
    ("Read @F6 and the highlighted month", f"Month {_be(20, 45, 1)}: from then on every month is time saved (about 3 hours in year 1, @F8)"),
    ("Change @F1 to 5 (a tiny monthly fix)", f"Month {_be(5, 45, 1)}: for a 5-minute job Power Query barely pays back in a year"),
    ("Set @F1 back to 20; change @F2 to 120 (a complex query)", f"Month {_be(20, 120, 1)}: still worth it for a report that runs for years"),
    ("Change @F3 to 20", "never: if a refresh takes as long as doing it by hand, automation buys nothing"),
], reset="Reset: 20, 45, 1 in @F1:@F3; delete @F4",
    cf=[("@B11:@G22", "=@$B11=@$F$6", "pick"), ("@F7", '=LEFT(@F7,1)="✔"', "good"), ("@F7", '=LEFT(@F7,1)="✘"', "bad")])]

_drug = [("Paracetamol 500mg (pack)", 120, 850), ("Amoxicillin 500mg (pack)", 85, 2400), ("ORS sachet", 240, 300),
         ("Insulin pen", 60, 6500), ("Vitamin C 1000mg", 150, 1200), ("Artemether-lumefantrine", 95, 3800)]
_typed = 3
_g274 = [[H("Product (Wuse pharmacy, March)", span=3), None, None, H("Units"), H("Price"), H("Sales")]]
for i, (p, u, pr) in enumerate(_drug, 2):
    sales = OUT(u * pr, "naira") if i - 2 == _typed else OUT(f"=@E{i}*@F{i}", "naira")
    _g274.append([C(p, span=3), None, None, IN(u, "int"), C(pr, "naira"), sales])
_n274 = len(_drug) + 1
_tot = sum(u * pr for _, u, pr in _drug)
_g274 += [[C("Total reported", span=3), None, None, None, None, OUT(f"=SUM(@G2:@G{_n274})", "naira")],
          [None],
          [SP("Audit: Units × Price recomputed"), None, None, None, OUT(f"=SUMPRODUCT(@E2:@E{_n274},@F2:@F{_n274})", "naira")],
          [SP("Can every naira be explained?"), None, None, None,
           OUT(f'=IF(@G{_n274 + 1}=@F{_n274 + 3},"✔ every naira is explained","✘ ₦"&TEXT(ABS(@G{_n274 + 1}-@F{_n274 + 3}),"#,##0")&" cannot be explained: a typed number")', span=4)]]
I["2.7.4"] = [LV("Audit trail: find the typed number", _g274, [
    ("Ask: all six Sales cells look the same. Which one was typed?", f"Take votes. The total is ₦{_tot:,} and @F{_n274 + 4} says ✔: a typed number hides until something changes"),
    ("Press Ctrl+` (Show Formulas). Press it again to switch back", f"Five Sales cells show =E×F; {_drug[_typed][0]} shows a bare number: no trail to follow"),
    (f"Change {_drug[_typed][0]} units @E{_typed + 2} to 75", f"Its Sales does not move; the audit line turns ✘ ₦{15 * _drug[_typed][2]:,}. In a meeting, nobody can prove where the old number came from"),
    ("Contrast Power Query: open any query from 2.6 and read Applied Steps", "Every change is a named step you can click and replay: that is auditability"),
], reset=f"Reset: {_drug[_typed][1]} in @E{_typed + 2}",
    cf=[(f"@F{_n274 + 4}", f'=LEFT(@F{_n274 + 4},1)="✔"', "good"), (f"@F{_n274 + 4}", f'=LEFT(@F{_n274 + 4},1)="✘"', "bad")])]

_q275 = [("Fix one misspelt name before a meeting in 5 minutes", "Excel", "a one-off: a formula or a retype is fastest"),
         ("The same bank export arrives every Monday", "Power Query", "it repeats: build once, Refresh weekly"),
         ("36 branch files in a folder must become one table", "Power Query", "many files: Get Data > From Folder"),
         ("Quick check: how many City cells end with a space?", "Excel", "a quick check: COUNTIF or a filter"),
         ("A 2-million-row transaction log", "Power Query", "too big for a sheet (1,048,576 rows); load to the Data Model"),
         ("Clean a 15-row guest list once for tonight's event", "Excel", "small and one-off"),
         ("The auditor asks how last quarter's total was produced", "Power Query", "Applied Steps show every step"),
         ("Unpivot 12 month columns in every monthly report", "Power Query", "Unpivot Other Columns repeats on Refresh")]
_g275 = [[H("Situation", span=4), None, None, None, H("Tool", span=2), None, H("Why", span=2)]]
for i, (q, a, why) in enumerate(_q275, 2):
    _g275.append([C(q, span=4), None, None, None, IN(None, span=2), None,
                  OUT(f'=IF(@F{i}="","",IF(@F{i}="{a}","✔ {why}","✘ think again"))', span=2)])
_n275 = len(_q275) + 1
_g275 += [[None], [SP("Score"), None, None, None, OUT(f'=COUNTIF(@H2:@H{_n275},"✔*")&" / {len(_q275)}"', ans=f"0 / {len(_q275)}")]]
I["2.7.5"] = [LV("Excel or Power Query? Class vote", _g275, [
    ("Read a situation; the class votes; pick the winning answer in column F", "✔ shows the reason; ✘ means discuss once more"),
    ("After all 8, read the score", "The pattern: one-off and small → Excel; repeats, many files or must be proved → Power Query"),
    ("Ask the class for a situation from their own work and vote on it", "Most real jobs repeat, which is why Power Query is worth the build time"),
], reset=f"Reset: select @F2:@F{_n275} and press Delete", dv=[(f"@F2:@F{_n275}", ["Excel", "Power Query"])],
    cf=[(f"@H2:@H{_n275}", '=LEFT(@H2,1)="✔"', "good"), (f"@H2:@H{_n275}", '=LEFT(@H2,1)="✘"', "bad")], heights={i: 30 for i in range(2, _n275 + 1)})]

d = B("2.7.6")
_g276 = [[SP("Power Query also replaces double spaces"), None, None, None, IN("No")],
         [None],
         [H("Source (· = space)", span=3), None, None, H("Excel: PROPER(TRIM())", span=2), None, H("Power Query", span=2), None, H("Same?")]]
for i in range(1, len(d) + 1):
    r = len(_g276) + 1
    x = f"INDEX(tSame[Customer],{i})"
    pq = _pqtrim(x)
    _g276.append([OUT(f'=SUBSTITUTE({x}," ","·")', span=3), None, None,
                  OUT(f'=SUBSTITUTE(PROPER(TRIM({x}))," ","·")', span=2), None,
                  OUT(f'=SUBSTITUTE(PROPER(IF(@$F$1="Yes",SUBSTITUTE({pq},"  "," "),{pq}))," ","·")', span=2), None,
                  OUT(f'=IF(@E{r}=@G{r},"✔","✘")')])
_a, _b = 4, 3 + len(d)
_n2 = [x for x in d.Customer if "  " in x.strip()]
_g276 += [[None],
          [SP("Rows that match"), None, None, None, OUT(f'=COUNTIF(@I{_a}:@I{_b},"✔")&" / {len(d)}"')],
          [SP("Rows in tSame now"), None, None, None, OUT("=ROWS(tSame)", "int")],
          [SP("Rows still raw in Excel until someone fills the formula down"), None, None, None, OUT(f"=@F{_b + 3}-{len(d)}", "int")],
          [SP("Rows still raw in Power Query after Refresh All"), None, None, None, OUT("=0", "int")]]
I["2.7.6"] = [LV("Same data, both tools: do they agree?", _g276, [
    ("Read the Same? column", f"{len(d) - len(_n2)} / {len(d)}: '{_n2[0].strip()}' differs. Text.Trim keeps an inner double space; Excel's TRIM squeezes it"),
    ("Change @F1 to Yes", f"{len(d)} / {len(d)}: one extra step (Replace Values '  ' with ' ') and the tools agree"),
    ("Type '  ngozi EZE ' under tSame", f"@F{_b + 4} shows 1: the Excel formulas above stop at {len(d)} rows. Power Query would clean it on Refresh All"),
    ("Do the Power Query way for real: tSame > From Table/Range > Trim > Clean > Capitalize Each Word > Close & Load", "Compare the loaded column with column E above"),
], reset="Reset: No in @F1; delete the new tSame row; delete the loaded sheet and its query",
    dv=[("@F1", ["Yes", "No"])], cf=[(f"@I{_a}:@I{_b}", f'=@I{_a}="✔"', "good"), (f"@I{_a}:@I{_b}", f'=@I{_a}="✘"', "bad"),
                                     (f"@F{_b + 4}", f"=@F{_b + 4}>0", "bad")])]


# ---------------------------------------------------------------- 2.8A part 1
d = B("2.8.1")
_ix = "(ROW({Bill:})-MIN(ROW({Bill:}))+1)"
I["2.8.1"] = [LV("SUM, the status bar, and the number that hides as text", [
    [SP("Add bills from row"), None, None, None, IN(1, "int")],
    [SP("to row"), None, None, None, IN(len(d), "int")],
    [None],
    [SP("SUM of those rows"), None, None, None, OUT(f"=SUMPRODUCT(({_ix}>=@F1)*({_ix}<=@F2),{{Bill:}})", "naira")],
    [SP("Bills in the selection"), None, None, None, OUT("=MAX(0,@F2-@F1+1)", "int")],
    [None],
    [SP("=SUM(Bill)", text=True), None, None, None, OUT("=SUM({Bill:})", "naira")],
    [SP("Every cell forced to a number: =SUMPRODUCT(--Bill)"), None, None, None, OUT("=SUMPRODUCT(--{Bill:})", "naira")],
    [SP("Check"), None, None, None, OUT('=IF(@F7=@F8,"✔ every bill is counted","✘ ₦"&TEXT(@F8-@F7,"#,##0")&" is stored as text: SUM skipped it")', span=4)],
], [
    ("Read @F7", f"₦{d.Bill.sum():,} billed across {len(d)} meters"),
    ("Set @F1 to 1 and @F2 to 5. Select {Bill@1}:{Bill@5} and read Sum on the status bar", f"Both say ₦{d.Bill.head(5).sum():,}: the status bar is a free SUM for a quick check"),
    (f"Click {{Bill@1}}, type '{d.Bill[0]} (apostrophe first) and press Enter", f"A green triangle; @F7 drops by ₦{d.Bill[0]:,} and @F9 turns ✘. SUM skips text, even text that looks like a number"),
    ("Fix it: select the cell > the ⚠ icon > Convert to Number", "@F9 is ✔ again"),
], reset=f"Reset: 1, {len(d)} in @F1:@F2; retype {{Bill@1}} as {d.Bill[0]} without the apostrophe",
    cf=[("@F9", '=LEFT(@F9,1)="✔"', "good"), ("@F9", '=LEFT(@F9,1)="✘"', "bad")])]

d = B("2.8.2")
_cat2 = sorted(d.Category.unique())
I["2.8.2"] = [LV("SUMIF builder: text conditions and number conditions", [
    [SP("Category"), None, None, None, IN("Groceries", span=2)],
    [SP("Sales in that category"), None, None, None, OUT('=SUMIF({Category:},@F1,{Sales:})', "naira")],
    [SP("The formula"), None, None, None, OUT('="=SUMIF(Category,"""&@F1&""",Sales)"', span=4)],
    [SP("Share of all sales"), None, None, None, OUT("=@F2/SUM({Sales:})", "pct")],
    [None],
    [SP("Sales condition"), None, None, None, IN(">")],
    [SP("Amount"), None, None, None, IN(200000, "naira")],
    [SP("Sales that meet it"), None, None, None, OUT('=SUMIF({Sales:},@F6&@F7)', "naira")],
    [SP("Orders that meet it"), None, None, None, OUT('=COUNTIF({Sales:},@F6&@F7)', "int")],
    [SP("The formula (amount in a cell: \">\"&F7)"), None, None, None, OUT('="=SUMIF(Sales,"""&@F6&@F7&""")"', span=4)],
], [
    ("Read @F2:@F4", f"Groceries: ₦{d[d.Category == 'Groceries'].Sales.sum():,}, only {d[d.Category == 'Groceries'].Sales.sum() / d.Sales.sum():.0%} of sales"),
    ("Change @F1 to Electronics", f"₦{d[d.Category == 'Electronics'].Sales.sum():,}, {d[d.Category == 'Electronics'].Sales.sum() / d.Sales.sum():.0%}: the store lives on electronics"),
    ("Read @F8:@F9", f"{(d.Sales > 200000).sum()} orders above ₦200,000 add up to ₦{d[d.Sales > 200000].Sales.sum():,}. With no sum_range, SUMIF adds the range it tests"),
    ("Change @F6 to < and @F7 to 50000", f"{(d.Sales < 50000).sum()} small orders, ₦{d[d.Sales < 50000].Sales.sum():,} in total"),
    ("In a spare cell type =SUMIF({Sales:},>200000)", "Excel refuses it: a condition with an operator must be text in quotes"),
], reset="Reset: Groceries in @F1; > in @F6; 200000 in @F7",
    dv=[("@F1", _cat2), ("@F6", [">", ">=", "<", "<="])])]

d = B("2.8.3")
_A = "(any)"
_z3, _c3, _p3 = sorted(d.Zone.unique()), sorted(d.Category.unique()), sorted(d.Payment.unique())
_cr = lambda c: f'IF({c}="{_A}","<>",{c})'
_crit3 = f"{{Zone:}},{_cr('@F1')},{{Category:}},{_cr('@F2')},{{Payment:}},{_cr('@F3')}"
_zero = next(((z, c) for z in _z3 for c in _c3 if not ((d.Zone == z) & (d.Category == c)).any()), None)
_sw = d[(d.Zone == "South-West") & (d.Category == "Electronics")]
I["2.8.3"] = [LV("Stack the conditions: SUMIFS can only shrink", [
    [SP("Zone"), None, None, None, IN(_A, span=2)],
    [SP("Category"), None, None, None, IN(_A, span=2)],
    [SP("Payment"), None, None, None, IN(_A, span=2)],
    [None],
    [SP("Total sales"), None, None, None, OUT(f"=SUMIFS({{Sales:}},{_crit3})", "naira")],
    [SP("Orders"), None, None, None, OUT(f"=COUNTIFS({_crit3})", "int")],
    [SP("The formula"), None, None, None,
     OUT(f'="=SUMIFS(Sales"&IF(@F1="{_A}","",", Zone, """&@F1&"""")&IF(@F2="{_A}","",", Category, """&@F2&"""")&IF(@F3="{_A}","",", Payment, """&@F3&"""")&")"', span=5)],
], [
    ("Ask first: can adding a condition ever make the total bigger?", "No: every extra condition can only remove orders"),
    ("Read @F5:@F6 with everything (any)", f"₦{d.Sales.sum():,} from {len(d)} orders"),
    ("Set @F1 to South-West", f"₦{d[d.Zone == 'South-West'].Sales.sum():,} from {(d.Zone == 'South-West').sum()} orders"),
    ("Add @F2 = Electronics", f"₦{_sw.Sales.sum():,} from {len(_sw)} orders: the first task's answer"),
    ("Add @F3 = Transfer", f"₦{_sw[_sw.Payment == 'Transfer'].Sales.sum():,} from {(_sw.Payment == 'Transfer').sum()} orders: the second task"),
] + ([(f"Set @F1 to {_zero[0]}, @F2 to {_zero[1]}, @F3 to (any)", "0 orders and ₦0: SUMIFS returns 0, not an error (AVERAGEIFS in 2.8.5 does not)")] if _zero else []),
    reset="Reset: (any) in @F1:@F3", dv=[("@F1", [_A] + _z3), ("@F2", [_A] + _c3), ("@F3", [_A] + _p3)], heights={7: 30})]

d = B("2.8.4")
_t4 = d.Total
I["2.8.4"] = [LV("What moves the mean? Blanks, zeros and one new student", [
    [SP("Absent student (26th) recorded as"), None, None, None, IN("Blank")],
    [None],
    [SP("AVERAGE of the 25 marked scripts"), None, None, None, OUT("=AVERAGE({Total:})", "dec1")],
    [SP("Class average with the absent student"), None, None, None,
     OUT('=IF(@F1="Blank",AVERAGE({Total:}),SUM({Total:})/(COUNT({Total:})+1))', "dec1")],
    [SP("Students counted"), None, None, None, OUT('=COUNT({Total:})+(@F1<>"Blank")', "int")],
    [None],
    [SP("A new student transfers in with"), None, None, None, IN(95, "int")],
    [SP("New average"), None, None, None, OUT("=(SUM({Total:})+@F7)/(COUNT({Total:})+1)", "dec1")],
    [SP("Moves the average by"), None, None, None, OUT("=@F8-@F3", "dec2")],
], [
    ("Read @F3", f"{_t4.mean():.1f}: the sum of {len(d)} totals divided by {len(d)}"),
    ("Change @F1 to 0", f"{_t4.sum() / (len(d) + 1):.1f}: a 0 is a score and drags the mean down. Leave a cell EMPTY when there is no score"),
    ("Read @F8:@F9, then change @F7 to 20", f"95 lifts the mean by {(_t4.sum() + 95) / (len(d) + 1) - _t4.mean():.2f}; 20 pulls it down by {_t4.mean() - (_t4.sum() + 20) / (len(d) + 1):.2f}: one extreme student moves it"),
    ("Select the Total column and read Average on the status bar", "The same as @F3"),
], reset="Reset: Blank in @F1; 95 in @F7", dv=[("@F1", ["Blank", "0"])])]
I["2.8.4"][0]["dv"] = [("@F1", ["Blank", "0"])]

d = B("2.8.5")
_w5, _p5 = sorted(d.Ward.unique()), sorted(d.Payer.unique())
_crit5 = f"{{Ward:}},{_cr('@F1')},{{Payer:}},{_cr('@F2')}"
_z5 = next(((w, p) for w in _w5 for p in _p5 if not ((d.Ward == w) & (d.Payer == p)).any()), None)
_ob = d[d.Ward == "Obeche"]
I["2.8.5"] = [LV("Average by ward and payer, and the #DIV/0! trap", [
    [SP("Ward"), None, None, None, IN("Obeche", span=2)],
    [SP("Payer"), None, None, None, IN(_A, span=2)],
    [None],
    [SP("Patients"), None, None, None, OUT(f"=COUNTIFS({_crit5})", "int")],
    [SP("Average stay (days)"), None, None, None, OUT(f"=AVERAGEIFS({{LOS:}},{_crit5})", "dec1")],
    [SP("Average bill"), None, None, None, OUT(f"=AVERAGEIFS({{Bill:}},{_crit5})", "naira")],
    [SP("Safe: =IFERROR(AVERAGEIFS(…),\"no patients\")"), None, None, None, OUT(f'=IFERROR(AVERAGEIFS({{LOS:}},{_crit5}),"no patients")', "dec1")],
], [
    ("Read @F4:@F6", f"Obeche: {len(_ob)} patients, {_ob.LOS.mean():.1f} days, ₦{_ob.Bill.mean():,.0f} on average"),
    ("Change @F2 to HMO", f"₦{_ob[_ob.Payer == 'HMO'].Bill.mean():,.0f} from {(_ob.Payer == 'HMO').sum()} patients: the second task"),
    ("Change @F1 to Mahogany, @F2 to (any)", f"{d[d.Ward == 'Mahogany'].LOS.mean():.1f} days: the fracture ward keeps patients far longer"),
] + ([(f"Set @F1 to {_z5[0]} and @F2 to {_z5[1]}", "No patients: @F5:@F6 show #DIV/0! (nothing to divide by); @F7 shows 'no patients'")] if _z5 else
     [("Type Gold in @F2 (a payer that does not exist)", "No patients: @F5:@F6 show #DIV/0!; @F7 shows 'no patients'")]),
    reset="Reset: Obeche in @F1; (any) in @F2", dv=[("@F1", [_A] + _w5), ("@F2", [_A] + _p5)] if _z5 else [("@F1", [_A] + _w5)])]

d = B("2.8.6")
_bl6 = [i + 1 for i, v in enumerate(d.HoursToResolve) if v != v]
_h6 = d.HoursToResolve.dropna()
I["2.8.6"] = [LV("Type and watch: which counter moves?", [
    [SP("=COUNT(HoursToResolve)", text=True), None, None, None, OUT("=COUNT({HoursToResolve:})", "int")],
    [SP("=COUNTA(HoursToResolve)", text=True), None, None, None, OUT("=COUNTA({HoursToResolve:})", "int")],
    [SP("=COUNTBLANK(HoursToResolve)", text=True), None, None, None, OUT("=COUNTBLANK({HoursToResolve:})", "int")],
    [SP("=ROWS(HoursToResolve)", text=True), None, None, None, OUT("=ROWS({HoursToResolve:})", "int")],
    [None],
    [SP("Average hours to resolve"), None, None, None, OUT("=AVERAGE({HoursToResolve:})", "dec1")],
], [
    ("Read the four counters", f"{len(_h6)} numbers, {len(_bl6)} blanks, {len(d)} rows: the blanks are the unresolved tickets"),
    (f"Type pending in {{HoursToResolve@{_bl6[0]}}}", f"COUNT stays {len(_h6)}; COUNTA goes to {len(_h6) + 1}; COUNTBLANK to {len(_bl6) - 1}. The average does not move: text is ignored"),
    ("Type 0 in the same cell instead", f"COUNT goes to {len(_h6) + 1} and the average falls to {_h6.sum() / (len(_h6) + 1):.1f}: a fake 'instant' resolution"),
    ("Press Delete on the cell", "Back to the start: an unresolved ticket should stay blank"),
], reset=f"Reset: delete {{HoursToResolve@{_bl6[0]}}}")]

d = B("2.8.7")
_bl7 = [i + 1 for i, v in enumerate(d.CSAT) if v != v]
I["2.8.7"] = [LV("The invisible entry: a space that COUNTA counts", [
    [SP("Tickets logged =COUNTA(TicketID)"), None, None, None, OUT("=COUNTA({TicketID:})", "int")],
    [SP("Scores given =COUNTA(CSAT)"), None, None, None, OUT("=COUNTA({CSAT:})", "int")],
    [SP("Numeric scores =COUNT(CSAT)"), None, None, None, OUT("=COUNT({CSAT:})", "int")],
    [SP("Cells that look empty but are not"), None, None, None, OUT("=COUNTA({CSAT:})-COUNT({CSAT:})", "int")],
    [SP("Response rate =COUNT(CSAT)/COUNTA(TicketID)"), None, None, None, OUT("=@F3/@F1", "pct0")],
    [SP("Check"), None, None, None, OUT('=IF(@F4=0,"✔ COUNTA and COUNT agree","✘ "&@F4&" CSAT cell(s) hold text or a space")', span=4)],
], [
    ("Read @F1:@F5", f"{len(d)} tickets, {len(d) - len(_bl7)} scores: {(len(d) - len(_bl7)) / len(d):.0%} response"),
    (f"Click {{CSAT@{_bl7[0]}}}, press Space, then Enter", f"The cell still looks empty, but COUNTA says {len(d) - len(_bl7) + 1} and @F6 turns ✘"),
    ("Press Delete on that cell", "✔ again: Delete empties a cell; Space does not"),
    ("Ask: which counter is 'scores given'?", "COUNT for a number column; COUNTA for a text column like TicketID"),
], reset=f"Reset: select {{CSAT@{_bl7[0]}}} and press Delete",
    cf=[("@F6", '=LEFT(@F6,1)="✔"', "good"), ("@F6", '=LEFT(@F6,1)="✘"', "bad")])]

d = B("2.8.8")
_bl8 = [i + 1 for i, v in enumerate(d.CSAT) if v != v]
_n8, _m8 = len(d), len(_bl8)
_pr8 = {p: int((d[d.CSAT.isna()].Priority == p).sum()) for p in ["High", "Medium", "Low"]}
I["2.8.8"] = [LV("Response-rate target: how many scores are missing?", [
    [SP("Target response rate"), None, None, None, IN(0.95, "pct0")],
    [None],
    [SP("Missing scores =COUNTBLANK(CSAT)"), None, None, None, OUT("=COUNTBLANK({CSAT:})", "int")],
    [SP("Response rate"), None, None, None, OUT("=1-@F3/ROWS({CSAT:})", "pct0")],
    [SP("Check"), None, None, None,
     OUT('=IF(@F4>=@F1,"✔ target met","✘ "&ROUNDUP(@F1*ROWS({CSAT:})-(ROWS({CSAT:})-@F3),0)&" more score(s) needed")', span=3)],
    [None],
    [SP("Priority"), None, None, None, IN("High")],
    [SP("Missing scores at that priority"), None, None, None, OUT('=SUMPRODUCT(({Priority:}=@F7)*({CSAT:}=""))', "int")],
], [
    ("Read @F3:@F5", f"{_m8} missing, {1 - _m8 / _n8:.0%} response: short of 95%"),
    ("Change @F1 to 90%", "✔: the same data passes or fails depending on the target"),
    (f"Set @F1 back to 95%. Type 4 in {{CSAT@{_bl8[0]}}} (the customer called back)", f"Missing {_m8 - 1}, {1 - (_m8 - 1) / _n8:.0%}: ✔"),
    ("Change @F7 through High, Medium, Low", "Missing scores by priority: " + ", ".join(f"{k} {v}" for k, v in _pr8.items())),
], reset=f"Reset: 95% in @F1; High in @F7; delete {{CSAT@{_bl8[0]}}}", dv=[("@F7", sorted(d.Priority.unique()))],
    cf=[("@F5", '=LEFT(@F5,1)="✔"', "good"), ("@F5", '=LEFT(@F5,1)="✘"', "bad")])]

d = B("2.8.9")
_q9 = [("How many loans have defaulted?", "Status", '"Default"', int((d.Status == "Default").sum())),
       ("How many are NOT current?", "Status", '"<>Current"', int((d.Status != "Current").sum())),
       ("How many are above ₦5m?", "LoanAmount", '">5000000"', int((d.LoanAmount > 5000000).sum())),
       ("How many branches start with I?", "Branch", '"I*"', int(d.Branch.str.startswith("I").sum())),
       ("How many are under ₦1m?", "LoanAmount", '"<1000000"', int((d.LoanAmount < 1000000).sum()))]
_g9 = [[H("Question", span=3), None, None, H("=COUNTIF(…)", text=True), H("Guess"), H("Actual"), H("")]]
for i, (q, col, crit, _) in enumerate(_q9, 2):
    _g9.append([C(q, span=3), None, None, C(f"{col}, {crit}"), IN(None, "int"),
                OUT(f'=IF(@F{i}="","?",COUNTIF({{{col}:}},{crit}))', "int", ans="?"),
                OUT(f'=IF(@F{i}="","",IF(@F{i}=@G{i},"✔","✘ off by "&ABS(@F{i}-@G{i})))', ans="")])
_n9 = len(_q9) + 1
_g9 += [[None], [SP("Score"), None, None, None, OUT(f'=COUNTIF(@H2:@H{_n9},"✔")&" / {len(_q9)}"', ans=f"0 / {len(_q9)}")]]
I["2.8.9"] = [LV("Guess, then COUNTIF: five kinds of condition", _g9, [
    ("Read a question and its condition; the class guesses; type the guess in column F", "The actual count appears only after a guess"),
    ("Point at the condition types", "Exact text, 'not equal' (<>), a number comparison, a wildcard (* = any characters)"),
    ("Answers", " · ".join(f"{lab} {a}" for lab, (_, _, _, a) in zip(["defaulted", "not current", "above ₦5m", "branch I*", "under ₦1m"], _q9))),
], reset=f"Reset: select @F2:@F{_n9} and press Delete",
    cf=[(f"@H2:@H{_n9}", '=@H2="✔"', "good"), (f"@H2:@H{_n9}", '=LEFT(@H2,1)="✘"', "bad")], heights={i: 30 for i in range(2, _n9 + 1)})]

d = B("2.8.10")
_ch10 = sorted(d.Channel.unique())


def _rate(ch, st):
    x = d[d.Channel == ch]
    m = (x.Status != "Stayed") if st == "<>Stayed" else (x.Status == st)
    return m.sum(), len(x), m.sum() / len(x)


_all = (d.Status != "Stayed").mean()
I["2.8.10"] = [LV("Is this channel worse than the hotel average?", [
    [SP("Channel"), None, None, None, IN("OTA", span=2)],
    [SP("Count as 'not stayed'"), None, None, None, IN("<>Stayed", span=2)],
    [None],
    [SP("Bookings in that channel =COUNTIF"), None, None, None, OUT("=COUNTIF({Channel:},@F1)", "int")],
    [SP("Not stayed =COUNTIFS"), None, None, None, OUT("=COUNTIFS({Channel:},@F1,{Status:},@F2)", "int")],
    [SP("Rate in that channel"), None, None, None, OUT("=IFERROR(@F5/@F4,0)", "pct")],
    [SP("Rate for the whole hotel"), None, None, None, OUT("=COUNTIF({Status:},@F2)/ROWS({Status:})", "pct")],
    [SP("Verdict"), None, None, None, OUT('=IF(@F6>@F7,"✘ worse than the hotel average","✔ at or better than the hotel average")', span=3)],
], [
    ("Read @F4:@F8", f"OTA: {_rate('OTA', '<>Stayed')[0]} of {_rate('OTA', '<>Stayed')[1]} not stayed, {_rate('OTA', '<>Stayed')[2]:.1%} against {_all:.1%} overall"),
    ("Change @F1 to Corporate", f"{_rate('Corporate', '<>Stayed')[2]:.1%}: worse than OTA. A count alone hides this; the rate shows it"),
    ("Change @F1 to Direct", f"{_rate('Direct', '<>Stayed')[2]:.1%}: ✔"),
    ("Set @F1 to OTA and @F2 to Cancelled, then No-show", f"OTA cancelled {_rate('OTA', 'Cancelled')[0]}, no-show {_rate('OTA', 'No-show')[0]}: COUNTIFS splits the problem"),
], reset="Reset: OTA in @F1; <>Stayed in @F2", dv=[("@F1", _ch10), ("@F2", ["<>Stayed", "Cancelled", "No-show"])],
    cf=[("@F8", '=LEFT(@F8,1)="✔"', "good"), ("@F8", '=LEFT(@F8,1)="✘"', "bad")])]


# ---------------------------------------------------------------- 2.8A part 2
d = B("2.8.11")
_r = "tSub[AnnualRent]"
_og = d[d.Area == "Old GRA PH"]
I["2.8.11"] = [LV("Filter it, hide it: which total notices?", [
    [SP("=SUM(tSub[AnnualRent])", text=True), None, None, None, OUT(f"=SUM({_r})", "naira")],
    [SP("=SUBTOTAL(9, …): skips rows a FILTER hides", text=True), None, None, None, OUT(f"=SUBTOTAL(9,{_r})", "naira")],
    [SP("=SUBTOTAL(109, …): also skips rows you HIDE", text=True), None, None, None, OUT(f"=SUBTOTAL(109,{_r})", "naira")],
    [SP("Listings visible =SUBTOTAL(103, tSub[ListingID])"), None, None, None, OUT("=SUBTOTAL(103,tSub[ListingID])", "int")],
    [SP("Average visible rent =SUBTOTAL(101, …)"), None, None, None, OUT(f"=SUBTOTAL(101,{_r})", "naira")],
], [
    ("Read @F1:@F5", f"All three totals agree: ₦{d.AnnualRent.sum():,} for {len(d)} listings"),
    ("Click tSub's Area ▾ and keep only Old GRA PH", f"SUM stays; both SUBTOTALs fall to ₦{_og.AnnualRent.sum():,} ({len(_og)} listings, ₦{_og.AnnualRent.mean():,.0f} on average)"),
    ("Clear the filter. Select the first two tSub rows (row headers) > right-click > Hide", f"SUM and SUBTOTAL(9) do not move; SUBTOTAL(109) drops by ₦{d.AnnualRent.head(2).sum():,}"),
    ("Select across the hidden rows > right-click > Unhide", "All agree again. Table Design > Total Row writes SUBTOTAL(109) for you"),
], reset="Reset: clear tSub's filter (Data > Clear) and unhide any hidden rows")]

d = B("2.8.12")
import numpy as _np
_ar = list(d.AnnualRent)
_lux = 150000000
I["2.8.12"] = [LV("One mansion: does the 'typical' rent change?", [
    [SP("A new Banana Island listing, annual rent"), None, None, None, IN(None, "naira")],
    [None],
    [SP("MEDIAN"), None, None, None, OUT('=IF(@F1="",MEDIAN({AnnualRent:}),MEDIAN({AnnualRent:},@F1))', "naira")],
    [SP("AVERAGE"), None, None, None, OUT('=IF(@F1="",AVERAGE({AnnualRent:}),AVERAGE({AnnualRent:},@F1))', "naira")],
    [SP("Average above median by"), None, None, None, OUT("=@F4/@F3-1", "pct0")],
    [SP("Report as the typical rent"), None, None, None,
     OUT('=IF(@F5>0.2,"MEDIAN: a few expensive homes pull the average up","either: they are close")', span=4)],
], [
    ("Read @F3:@F5", f"Median ₦{_np.median(_ar):,.0f}, average ₦{_np.mean(_ar):,.0f}: already {_np.mean(_ar) / _np.median(_ar) - 1:.0%} apart"),
    (f"Type {_lux} in @F1", f"The average jumps to ₦{_np.mean(_ar + [_lux]):,.0f}; the median only moves to ₦{_np.median(_ar + [_lux]):,.0f}"),
    ("Ask: a family earning ₦6m a year asks 'what does rent cost here?' Which number do you give?", "The median: half the listings are cheaper, half dearer"),
], reset="Reset: delete @F1", cf=[("@F6", '=LEFT(@F6,6)="MEDIAN"', "pick")])]

d = B("2.8.13")
_nc = d.Nights.value_counts()
I["2.8.13"] = [LV("Guess the typical stay, then break the mode", [
    [SP("The class's guess: most common number of nights"), None, None, None, IN(None, "int")],
    [SP("MODE.SNGL(Nights)"), None, None, None, OUT('=IF(@F1="","?",MODE.SNGL({Nights:}))', "int", ans="?")],
    [SP("Check"), None, None, None, OUT('=IF(@F1="","",IF(@F1=@F2,"✔","✘"))', ans="")],
    [SP("Bookings with that many nights"), None, None, None, OUT('=IF(@F1="","",COUNTIF({Nights:},@F2))', "int", ans="")],
    [SP("Runner-up count"), None, None, None, OUT('=IF(@F1="","",LARGE(INDEX(COUNTIF({Nights:},{1,2,3,4,5,6}),0),2))', "int", ans="")],
    [None],
    [SP("Most common party size =MODE.SNGL(Guests)"), None, None, None, OUT("=MODE.SNGL({Guests:})", "int")],
], [
    ("The class guesses; type it in @F1", f"MODE.SNGL says {int(_nc.idxmax())} nights ({int(_nc.max())} bookings); the runner-up has {int(_nc.iloc[1])}"),
    (f"Type 5 over {{Nights@1}} (a {d.Nights[0]}-night booking)", f"The mode flips to 5: with {int(_nc.max())} vs {int(_nc.iloc[1])}, one booking decides. On small data the mode is fragile"),
    ("Ask: when is the mode the right 'typical'?", "For counts and categories (nights, party size, shoe size), where an average like 3.4 nights means nothing"),
], reset=f"Reset: delete @F1; retype {d.Nights[0]} in {{Nights@1}}",
    cf=[("@F3", '=@F3="✔"', "good"), ("@F3", '=@F3="✘"', "bad")])]

d = B("2.8.14")
_ms = ["RainfallMm", "MaxTempC", "Humidity"]
_pick = lambda f: "CHOOSE(MATCH(@F1,{" + ",".join(f'"{m}"' for m in _ms) + "},0)," + ",".join(f.format(m) for m in _ms) + ")"
_fmt = lambda v: f'IF(@F1="Humidity",TEXT({v},"0%"),IF(@F1="MaxTempC",TEXT({v},"0.0")&" °C",TEXT({v},"0")&" mm"))'
_g214 = [[SP("Measure"), None, None, None, IN("RainfallMm", span=2)],
         [None],
         [SP("MAX"), None, None, None, OUT("=" + _fmt(_pick("MAX({{{0}:}})")))],
         [SP("…in which month? =INDEX(Month, MATCH(MAX(…), …, 0))"), None, None, None,
          OUT("=" + _pick("INDEX({{Month:}},MATCH(MAX({{{0}:}}),{{{0}:}},0))"))],
         [SP("MIN, and its first month"), None, None, None, OUT("=" + _fmt(_pick("MIN({{{0}:}})"))),
          OUT("=" + _pick("INDEX({{Month:}},MATCH(MIN({{{0}:}}),{{{0}:}},0))"))],
         [SP("Months sharing that minimum"), None, None, None, OUT("=" + _pick("COUNTIF({{{0}:}},MIN({{{0}:}}))"), "int")],
         [None],
         [H("Month"), H("Bar (longest = MAX)", span=5)]]
for k in range(1, 13):
    r = len(_g214) + 1
    _g214.append([OUT(f"=INDEX({{Month:}},{k})"),
                  OUT('=REPT("█",ROUND(' + _pick(f"INDEX({{{{{{0}}:}}}},{k})/MAX({{{{{{0}}:}}}})".replace("{{{{{{0}}:}}}}", "{{{0}:}}")) + '*30,0))', "bar", span=5)])
for row in _g214[-12:]:
    row[1]["role"] = "bar"
I["2.8.14"] = [LV("MAX gives the value; MATCH finds the month", _g214, [
    ("Read @F3:@F4", f"{d.RainfallMm.max()} mm in {d.Month[d.RainfallMm.idxmax()]}: MAX alone cannot say which month"),
    ("Change @F1 to MaxTempC", f"{d.MaxTempC.max()} °C in {d.Month[d.MaxTempC.idxmax()]}: Kano is hottest BEFORE the rains"),
    ("Change @F1 to Humidity", f"{d.Humidity.max():.0%} in {d.Month[d.Humidity.idxmax()]}, with the rain"),
    ("Back to RainfallMm. Read @F5:@F6", f"MIN is 0 and MATCH names {d.Month[d.RainfallMm.idxmin()]}, but {int((d.RainfallMm == 0).sum())} months share it: MATCH returns only the first"),
], reset="Reset: RainfallMm in @F1", dv=[("@F1", _ms)],
    cf=[("@B9:@C20", "=@$B9=@$F$4", "pick")])]

d = B("2.8.15")
_st, _mo = ["(all)"] + list(dict.fromkeys(d.State)), ["(all)"] + list(dict.fromkeys(d.Month))
_c15 = '{State:},IF(@F1="(all)","<>",@F1),{Month:},IF(@F2="(all)","<>",@F2)'
_jun = d[d.Month == "Jun"].PricePerLitre
_bo = d[d.State == "Borno"].PricePerLitre
I["2.8.15"] = [LV("Cheapest, dearest, and the gap between", [
    [SP("State"), None, None, None, IN("(all)", span=2)],
    [SP("Month"), None, None, None, IN("(all)", span=2)],
    [None],
    [SP("Cheapest =MINIFS(Price, …)"), None, None, None, OUT(f"=MINIFS({{PricePerLitre:}},{_c15})", "naira")],
    [SP("Dearest =MAXIFS(Price, …)"), None, None, None, OUT(f"=MAXIFS({{PricePerLitre:}},{_c15})", "naira")],
    [SP("Gap per litre"), None, None, None, OUT("=@F5-@F4", "naira")],
    [SP("On a 50-litre generator tank"), None, None, None, OUT("=@F6*50", "naira")],
    [SP("Price records matched"), None, None, None, OUT(f"=COUNTIFS({_c15})", "int")],
], [
    ("Read @F4:@F8", f"₦{d.PricePerLitre.min():,} ({d.State[d.PricePerLitre.idxmin()]}, {d.Month[d.PricePerLitre.idxmin()]}) to ₦{d.PricePerLitre.max():,}: ₦{(d.PricePerLitre.max() - d.PricePerLitre.min()) * 50:,} difference on one tank"),
    ("Change @F2 to Jun", f"₦{_jun.min():,} to ₦{_jun.max():,} across the five states in one month"),
    ("Set @F1 to Borno, @F2 to (all)", f"₦{_bo.min():,} to ₦{_bo.max():,}: one state over six months"),
    ("Ask: which gap is bigger, between states or across months?", "Compare @F6 for one month against one state: distance from the depots matters as much as time"),
], reset="Reset: (all) in @F1:@F2", dv=[("@F1", _st), ("@F2", _mo)])]

d = B("2.8.16")
_ys = sorted(d.YieldTonnes, reverse=True)
I["2.8.16"] = [LV("Pick k: who stands on the podium?", [
    [SP("k (1 = best)"), None, None, None, IN(1, "int")],
    [None],
    [SP("=LARGE(YieldTonnes, k)", text=True), None, None, None, OUT("=LARGE({YieldTonnes:},@F1)", "dec1")],
    [SP("Farm"), None, None, None, OUT("=INDEX({FarmID:},MATCH(@F3,{YieldTonnes:},0))")],
    [SP("Crop, state"), None, None, None, OUT('=INDEX({Crop:},MATCH(@F3,{YieldTonnes:},0))&", "&INDEX({State:},MATCH(@F3,{YieldTonnes:},0))', span=3)],
    [SP("Yield per hectare"), None, None, None, OUT("=@F3/INDEX({Hectares:},MATCH(@F3,{YieldTonnes:},0))", "dec1")],
    [SP("Same as MAX? / MIN?"), None, None, None,
     OUT('=IF(@F3=MAX({YieldTonnes:}),"= MAX",IF(@F3=MIN({YieldTonnes:}),"= MIN","between"))')],
], [
    ("Step @F1 through 1, 2, 3", f"{_ys[0]}, {_ys[1]}, {_ys[2]} tonnes: LARGE builds the podium without sorting the table"),
    ("Read @F6 for k = 1", "Cassava's tonnes are not comparable with maize or rice: rank like with like"),
    (f"Change @F1 to {len(d)}", f"{_ys[-1]} t, the same as MIN: LARGE(range, count) is the smallest"),
    (f"Change @F1 to {len(d) + 1}", "#NUM!: there is no 21st value"),
], reset="Reset: 1 in @F1", cf=[("@F7", '=@F7<>"between"', "pick")])]

d = B("2.8.17")
_f17 = d.sort_values("ActualMins").reset_index(drop=True)
_g217 = [[SP("Show the fastest"), None, None, None, IN(5, "int")],
         [None],
         [H("k"), H("Minutes"), H("Rider", span=2), None, H("Km"), H("Min per km")]]
for k in range(1, 8):
    r = len(_g217) + 1
    m = f"MATCH(@C{r},{{ActualMins:}},0)"
    a = dict(ans="") if k > 5 else {}
    _g217.append([C(k, "int"), OUT(f'=IF({k}>@$F$1,"",SMALL({{ActualMins:}},{k}))', "int", **(a or dict(ans=float(_f17.ActualMins[k - 1])))),
                  OUT(f'=IF({k}>@$F$1,"",INDEX({{Rider:}},{m}))', span=2, **(a or dict(ans=_f17.Rider[k - 1]))), None,
                  OUT(f'=IF({k}>@$F$1,"",INDEX({{Km:}},{m}))', "dec1", **(a or dict(ans=float(_f17.Km[k - 1])))),
                  OUT(f'=IF({k}>@$F$1,"",@C{r}/@F{r})', "dec1", **(a or dict(ans=float(_f17.ActualMins[k - 1] / _f17.Km[k - 1]))))])
I["2.8.17"] = [LV("The fastest deliveries: fastest riders, or shortest trips?", _g217, [
    ("Read the list", f"{_f17.Rider[0]}: {int(_f17.ActualMins[0])} minutes, but only {_f17.Km[0]} km"),
    ("Point at Min per km", f"{_f17.Rider[4]}'s {int(_f17.ActualMins[4])} minutes covered {_f17.Km[4]} km: {_f17.ActualMins[4] / _f17.Km[4]:.1f} min/km, the best pace on the list"),
    ("Change @F1 to 7", "Two more rows; SMALL(range, k) needs no sorting"),
    ("Ask: what should the bonus reward?", "SMALL finds the smallest number, not the best performer. Choose the measure first"),
], reset="Reset: 5 in @F1", dv=[("@F1", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": 7})])]

d = B("2.8.18")
I["2.8.18"] = [LV("Digits: kobo, naira, hundreds, thousands", [
    [SP("Campaign"), None, None, None, IN("Radio Lagos", span=2)],
    [SP("Digits"), None, None, None, IN(0, "int")],
    [None],
    [SP("Spend ÷ Leads (every decimal)"), None, None, None, OUT("=INDEX({Spend:},MATCH(@F1,{Campaign:},0))/INDEX({Leads:},MATCH(@F1,{Campaign:},0))", "dec4")],
    [SP("ROUND(…, digits)"), None, None, None, OUT("=ROUND(@F4,@F2)", "gen")],
    [SP("The formula"), None, None, None, OUT('="=ROUND(Spend/Leads, "&@F2&")"', span=3)],
    [None],
    [SP("Budget for 1,000 more leads: rounded rate"), None, None, None, OUT("=1000*@F5", "naira")],
    [SP("…exact rate"), None, None, None, OUT("=1000*@F4", "naira")],
], [
    ("Read @F4:@F5", f"₦{d.Spend[0] / d.Leads[0]:,.4f} becomes ₦{round(d.Spend[0] / d.Leads[0]):,}"),
    ("Change @F2 to 2, then -2, then -3", f"Kobo; nearest ₦100 ({round(d.Spend[0] / d.Leads[0], -2):,.0f}); nearest ₦1,000 ({round(d.Spend[0] / d.Leads[0], -3):,.0f}). Negative digits round to the LEFT of the point"),
    ("At -3, compare @F8 and @F9", "Rounding early changes every number built on it: round the final answer, not the inputs"),
    ("Set @F2 to 0. Select @F4 and press Ctrl+Shift+1 (0 decimals)", "It LOOKS rounded, but @F9 still uses every decimal: formatting is not rounding"),
], reset="Reset: Radio Lagos in @F1; 0 in @F2; Home > Number format of @F4 back to 0.0000 (Ctrl+Z)",
    dv=[("@F1", list(d.Campaign)), ("@F2", [2, 1, 0, -1, -2, -3])])]

d = B("2.8.19")
_pr19 = "Rice 50kg"
_x19 = d[d.Product == _pr19].iloc[0]
_sh = int(_x19.ReorderLevel - _x19.Stock)
_g219 = [[SP("Product"), None, None, None, IN(_pr19, span=2)],
         [SP("Units per carton"), None, None, None, IN(12, "int")],
         [None],
         [SP("Units short of the reorder level"), None, None, None,
          OUT("=MAX(0,INDEX({ReorderLevel:},MATCH(@F1,{Product:},0))-INDEX({Stock:},MATCH(@F1,{Product:},0)))", "int")],
         [SP("Cartons exactly"), None, None, None, OUT("=@F4/@F2", "dec2")],
         [None],
         [H("Function", span=4), None, None, None, H("Cartons"), H("Units still short", span=2)]]
for i, fn in enumerate(["ROUNDUP", "ROUND", "ROUNDDOWN"], 8):
    _g219.append([C(f"={fn}(cartons, 0)", span=4, text=True), None, None, None, OUT(f"={fn}(@F5,0)", "int"),
                  OUT(f'=IF(@F4-@F{i}*@F2>0,"✘ "&(@F4-@F{i}*@F2)&" units short","✔ covered")', span=2)])
_gc = d[d.Product == "Gas cooker"].iloc[0]
I["2.8.19"] = [LV("Order cartons: which rounding keeps the shelf full?", _g219, [
    ("Read the three rows", f"{_pr19}: {_sh} units short = {_sh / 12:.2f} cartons. ROUNDUP orders {-(-_sh // 12)}; ROUND and ROUNDDOWN order {round(_sh / 12)} and leave {_sh - 12 * round(_sh / 12)} short"),
    ("Change @F1 to Gas cooker", f"{int(_gc.ReorderLevel - _gc.Stock)} short: ROUND orders 1, ROUNDDOWN orders 0 cartons"),
    ("Change @F1 to Mattress 6x6", "0 short: stock is above the reorder level, so nothing to order"),
    ("Change @F2 to 6 (smaller cartons)", "Fewer spare units: ROUNDUP wastes less with small packs"),
], reset=f"Reset: {_pr19} in @F1; 12 in @F2", dv=[("@F1", list(d.Product))],
    cf=[("@F8:@F10", '=LEFT(@F8,1)="✔"', "good"), ("@F8:@F10", '=LEFT(@F8,1)="✘"', "bad")])]

d = B("2.8.20")
import datetime as _dt
assert d.Name.is_unique
_yrs = {n: (_dt.date(2025, 6, 30) - h).days / 365.25 for n, h in zip(d.Name, d.HireDate)}
_bo20 = min((n for n in _yrs if 4.5 <= _yrs[n] < 5), key=lambda n: _yrs[n])
_hd = "INDEX({HireDate:},MATCH(@F1,{Name:},0))"
I["2.8.20"] = [LV("Long-service award: ROUND or ROUNDDOWN?", [
    [SP("Staff member"), None, None, None, IN(_bo20, span=2)],
    [SP("As at"), None, None, None, IN("=DATE(2025,6,30)", "date")],
    [SP("Award after (years)"), None, None, None, IN(5, "int")],
    [None],
    [SP("Hired"), None, None, None, OUT(f"={_hd}", "date")],
    [SP("Years, every decimal"), None, None, None, OUT(f"=(@F2-@F5)/365.25", "dec2")],
    [H("Function", span=4), None, None, None, H("Years"), H("Award?", span=2)],
    [C("=ROUNDDOWN(years, 0)", span=4, text=True), None, None, None, OUT("=ROUNDDOWN(@F6,0)", "int"),
     OUT('=IF(@F8>=@F3,"✔ award","✘ not yet")', span=2)],
    [C("=ROUND(years, 0)", span=4, text=True), None, None, None, OUT("=ROUND(@F6,0)", "int"),
     OUT('=IF(@F9>=@F3,"✔ award","✘ not yet")', span=2)],
    [SP("Do they agree?"), None, None, None, OUT('=IF(@G8=@G9,"✔ same decision","✘ ROUND gives the award "&TEXT(@F3-@F6,"0.00")&" years early")', span=4)],
], [
    ("Read the table", f"{_bo20}: {_yrs[_bo20]:.2f} years. ROUND says {round(_yrs[_bo20])}, an award {5 - _yrs[_bo20]:.2f} years early; ROUNDDOWN says {int(_yrs[_bo20])}"),
    ("Change @F2 to 30/06/2026", f"{_yrs[_bo20] + 1:.2f} years: both agree, award earned"),
    ("Set @F2 back. Pick other staff in @F1", "Completed years are always ROUNDDOWN: an age or a service length never rounds up"),
], reset=f"Reset: {_bo20} in @F1; =DATE(2025,6,30) in @F2; 5 in @F3", dv=[("@F1", list(d.Name))],
    cf=[("@G8:@G9", '=LEFT(@G8,1)="✔"', "good"), ("@G8:@G9", '=LEFT(@G8,1)="✘"', "bad"),
        ("@F10", '=LEFT(@F10,1)="✔"', "good"), ("@F10", '=LEFT(@F10,1)="✘"', "bad")])]


# ---------------------------------------------------------------- 2.8A part 3
d = B("2.8.21")
_gap = d.Sales - d.Target
I["2.8.21"] = [LV("Do the overs hide the unders?", [
    [SP("Store"), None, None, None, IN("Garki", span=2)],
    [SP("Tolerance (±)"), None, None, None, IN(0.05, "pct0")],
    [None],
    [SP("Sales − Target"), None, None, None, OUT("=INDEX({Sales:},MATCH(@F1,{Store:},0))-INDEX({Target:},MATCH(@F1,{Store:},0))", "naira")],
    [SP("=ABS(Sales − Target)", text=True), None, None, None, OUT("=ABS(@F4)", "naira")],
    [SP("Gap as % of target"), None, None, None, OUT("=@F5/INDEX({Target:},MATCH(@F1,{Store:},0))", "pct")],
    [SP("Verdict"), None, None, None, OUT('=IF(@F6<=@F2,"✔ within tolerance",IF(@F4>0,"✘ over by more than "&TEXT(@F2,"0%")&": was the target too low?","✘ under by more than "&TEXT(@F2,"0%")))', span=4)],
    [None],
    [SP("All stores: total of Sales − Target"), None, None, None, OUT("=SUM({Sales:})-SUM({Target:})", "naira")],
    [SP("All stores: total of ABS gaps"), None, None, None, OUT("=SUMPRODUCT(ABS({Sales:}-{Target:}))", "naira")],
    [SP("Stores within tolerance"), None, None, None, OUT("=SUMPRODUCT(--(ABS({Sales:}-{Target:})/{Target:}<=@F2))", "int")],
], [
    ("Read @F4:@F7 for Garki", f"Sales − Target is −{abs(int(_gap[4])):,}; ABS gives the size of the miss, ₦{abs(int(_gap[4])):,}, {abs(_gap[4]) / d.Target[4]:.0%} off"),
    ("Read @F9:@F10", f"Netted, the chain is ₦{int(_gap.sum()):,} over target; in absolute terms stores missed by ₦{int(_gap.abs().sum()):,}. The overs hide the unders"),
    ("Change @F1 to Lekki", f"₦{int(_gap[1]):,} OVER: ABS treats a big beat like a big miss. Both mean the target was wrong"),
    ("Change @F2 to 10%", f"{int((_gap.abs() / d.Target <= 0.10).sum())} of {len(d)} stores within ±10% (vs {int((_gap.abs() / d.Target <= 0.05).sum())} at ±5%)"),
], reset="Reset: Garki in @F1; 5% in @F2", dv=[("@F1", list(d.Store))],
    cf=[("@F7", '=LEFT(@F7,1)="✔"', "good"), ("@F7", '=LEFT(@F7,1)="✘"', "bad")])]

d = B("2.8.22")
_lo = d.sort_values("Total").iloc[0]
I["2.8.22"] = [LV("Move the pass mark: who crosses the line?", [
    [SP("Pass mark"), None, None, None, IN(50, "int")],
    [SP("Test"), None, None, None, IN(">=")],
    [SP("Student"), None, None, None, IN(_lo.Name, span=2)],
    [None],
    [SP("Total"), None, None, None, OUT("=INDEX({Total:},MATCH(@F3,{Name:},0))", "int")],
    [SP("Result"), None, None, None, OUT('=IF(IF(@F2=">=",@F5>=@F1,@F5>@F1),"Pass","Fail")')],
    [SP("The formula"), None, None, None, OUT('="=IF(Total"&@F2&@F1&", ""Pass"", ""Fail"")"', span=3)],
    [None],
    [SP("Passes"), None, None, None, OUT('=COUNTIF({Total:},@F2&@F1)', "int")],
    [SP("Fails"), None, None, None, OUT("=ROWS({Total:})-@F9", "int")],
    [SP("Exactly on the mark (> vs >= decides them)"), None, None, None, OUT("=COUNTIF({Total:},@F1)", "int")],
], [
    ("Read @F5:@F7", f"{_lo.Name}: {_lo.Total}, Fail. {int((d.Total >= 50).sum())} pass, {int((d.Total < 50).sum())} fail"),
    ("Change @F3 to Adaeze Garba", f"{d.Total[0]}: Pass"),
    ("Change @F1 to 51", f"Still Pass with >=; {int((d.Total == 51).sum())} students sit exactly on 51"),
    ("Change @F2 to >", f"Those {int((d.Total == 51).sum())} now FAIL: > or >= is a policy decision; read the regulation before writing the IF"),
], reset=f"Reset: 50 in @F1; >= in @F2; {_lo.Name} in @F3", dv=[("@F2", [">=", ">"]), ("@F3", {"validate": "list", "source": "={Name:}"})],
    cf=[("@F6", '=@F6="Pass"', "good"), ("@F6", '=@F6="Fail"', "bad")])]

d = B("2.8.23")
_bands = [("A", 70), ("B", 60), ("C", 50), ("D", 45), ("E", 40)]
_g223 = [[SP(f"{g} from"), None, None, None, IN(v, "int")] for g, v in _bands]
_g223 += [[SP('End with TRUE, "F"', text=True), None, None, None, IN("Yes")],
          [SP("Student"), None, None, None, IN(_lo.Name, span=2)],
          [SP("Grade =IFS(…)"), None, None, None,
           OUT('=IFS(INDEX({Total:},MATCH(@F7,{Name:},0))>=@F1,"A",INDEX({Total:},MATCH(@F7,{Name:},0))>=@F2,"B",INDEX({Total:},MATCH(@F7,{Name:},0))>=@F3,"C",'
               'INDEX({Total:},MATCH(@F7,{Name:},0))>=@F4,"D",INDEX({Total:},MATCH(@F7,{Name:},0))>=@F5,"E",@F6="Yes","F")', ans="E")],
          [None],
          [H("Grade"), H("Students"), H("", span=4)]]
_r0 = len(_g223) + 1
for j, (g, _) in enumerate(_bands):
    r = _r0 + j
    hi = f'"<"&@F{j}' if j else None
    cnt = f'COUNTIFS({{Total:}},">="&@F{j + 1}' + (f',{{Total:}},"<"&@F{j})' if j else ")")
    _g223.append([C(g), OUT("=" + cnt, "int"), OUT(f'=REPT("█",@C{r})', "bar", span=4)])
_g223.append([C("F"), OUT('=IF(@F6="Yes",COUNTIF({Total:},"<"&@F5),0)', "int"), OUT(f'=REPT("█",@C{_r0 + 5})', "bar", span=4)])
_g223.append([C("#N/A"), OUT('=IF(@F6="Yes",0,COUNTIF({Total:},"<"&@F5))', "int"), OUT(f'=REPT("█",@C{_r0 + 6})', "bar", span=4)])
I["2.8.23"] = [LV("Grade bands: edit them, then drop the safety net", _g223, [
    ("Read the distribution", f"{', '.join(f'{g} {n}' for g, n in zip('ABCDE', [int(((d.Total >= lo) & (d.Total < hi)).sum()) for lo, hi in [(70, 999), (60, 70), (50, 60), (45, 50), (40, 45)]]))}; nobody below 40"),
    ("Change @F5 (E from) to 45", f"{int((d.Total < 45).sum())} students drop to F: {_lo.Name} is one (@F8)"),
    ("Change @F6 to No", "The F row becomes #N/A: with no final TRUE, IFS has no answer for them. Always end IFS with TRUE"),
    ("Change @F1 (A from) to 75", f"Only {int((d.Total >= 75).sum())} A: each band is a policy line, and the counts follow it"),
], reset="Reset: 70, 60, 50, 45, 40 in @F1:@F5; Yes in @F6; " + _lo.Name + " in @F7",
    dv=[("@F6", ["Yes", "No"]), ("@F7", {"validate": "list", "source": "={Name:}"})],
    cf=[(f"@B{_r0 + 6}:@C{_r0 + 6}", f"=@$C${_r0 + 6}>0", "bad")])]

d = B("2.8.24")
_lid = "LN-6005"
_xl = d[d.LoanID == _lid].iloc[0]
_ln = lambda c: f"INDEX({{{c}:}},MATCH(@F1,{{LoanID:}},0))"
I["2.8.24"] = [LV("Fast-track rule: both tests, or no fast track", [
    [SP("Loan"), None, None, None, IN(_lid, span=2)],
    [SP("Amount must be under"), None, None, None, IN(2000000, "naira")],
    [SP("Rate must be at most"), None, None, None, IN(0.21, "pct0")],
    [None],
    [H("Test", span=4), None, None, None, H("This loan"), H("Loans passing", span=2)],
    [C("Amount < limit", span=4), None, None, None, OUT(f"={_ln('LoanAmount')}<@F2"), OUT('=COUNTIF({LoanAmount:},"<"&@F2)', "int", span=2)],
    [C("Rate <= limit", span=4), None, None, None, OUT(f"={_ln('InterestRate')}<=@F3"), OUT('=COUNTIF({InterestRate:},"<="&@F3)', "int", span=2)],
    [C("=AND(both)", span=4, text=True), None, None, None, OUT("=AND(@F6,@F7)"),
     OUT('=COUNTIFS({LoanAmount:},"<"&@F2,{InterestRate:},"<="&@F3)', "int", span=2)],
    [SP("Decision"), None, None, None, OUT('=IF(@F8,"✔ fast-track","✘ normal review")', span=3)],
], [
    ("Read the table", f"{_lid}: ₦{_xl.LoanAmount:,} at {_xl.InterestRate:.0%}: both TRUE, so AND is TRUE"),
    ("Change @F1 to LN-6013", "Small loan (TRUE) but 27% (FALSE): one FALSE makes AND FALSE"),
    ("Read the 'Loans passing' column", f"{int((d.LoanAmount < 2e6).sum())} pass the amount test, {int((d.InterestRate <= 0.21).sum())} the rate test, only {int(((d.LoanAmount < 2e6) & (d.InterestRate <= 0.21)).sum())} both: AND is strict"),
    ("Change @F3 to 24%", f"{int(((d.LoanAmount < 2e6) & (d.InterestRate <= 0.24)).sum())} qualify: the risk team sets the limits, the formula follows"),
], reset=f"Reset: {_lid} in @F1; 2000000 in @F2; 21% in @F3", dv=[("@F1", list(d.LoanID))],
    cf=[("@F6:@F8", "=@F6=TRUE", "good"), ("@F6:@F8", "=@F6=FALSE", "bad"),
        ("@F9", '=LEFT(@F9,1)="✔"', "good"), ("@F9", '=LEFT(@F9,1)="✘"', "bad")])]

d = B("2.8.25")
_rt = d.Rating.fillna(0)
_calls = int(((d.Status == "Late") | (_rt <= 2)).sum())
_dl = lambda c: f"INDEX({{{c}:}},MATCH(@F1,{{DeliveryID:}},0))"
I["2.8.25"] = [LV("Call list: one TRUE is enough", [
    [SP("Delivery"), None, None, None, IN("DL-7007", span=2)],
    [SP("Call if rating is at most"), None, None, None, IN(2, "int")],
    [None],
    [C("Status = \"Late\"", span=4), None, None, None, OUT(f'={_dl("Status")}="Late"')],
    [C("Rating <= limit", span=4), None, None, None, OUT(f"={_dl('Rating')}<=@F2")],
    [C("=OR(either)", span=4, text=True), None, None, None, OUT("=OR(@F4,@F5)")],
    [SP("Rating cell"), None, None, None, OUT(f'=IF({_dl("Rating")}="","(empty)",{_dl("Rating")})')],
    [None],
    [SP("Customers to call"), None, None, None, OUT('=SUMPRODUCT(--(({Status:}="Late")+({Rating:}<=@F2)>0))', "int", ans=_calls)],
], [
    ("Read @F4:@F7 for DL-7007", "A FAILED delivery with no rating, yet 'Rating <= 2' is TRUE: Excel treats an empty cell as 0"),
    ("Change @F1 to DL-7001", "Late (TRUE), rated 5 (FALSE): OR is TRUE, so we call"),
    ("Change @F1 to DL-7019", "On time but rated 2: OR is TRUE again"),
    ("Read @F9, then change @F2 to 3", f"{_calls} calls at ≤2; {int(((d.Status == 'Late') | (_rt <= 3)).sum())} at ≤3. Guard empty cells with AND(Rating<>\"\", Rating<=2) when blank should not count"),
], reset="Reset: DL-7007 in @F1; 2 in @F2", dv=[("@F1", list(d.DeliveryID))],
    cf=[("@F4:@F6", "=@F4=TRUE", "good"), ("@F4:@F6", "=@F4=FALSE", "bad")])]

d = B("2.8.26")
_ry = int((d.Readmitted == "Yes").sum())
I["2.8.26"] = [LV("NOT 'Yes' is not the same as 'No'", [
    [SP("Patient"), None, None, None, IN("MSH-2005", span=2)],
    [SP("=NOT(Readmitted=\"Yes\")", text=True), None, None, None, OUT('=NOT(INDEX({Readmitted:},MATCH(@F1,{PatientID:},0))="Yes")')],
    [None],
    [SP("Readmitted =COUNTIF(…,\"Yes\")"), None, None, None, OUT('=COUNTIF({Readmitted:},"Yes")', "int")],
    [SP("NOT readmitted =COUNTIF(…,\"<>Yes\")"), None, None, None, OUT('=COUNTIF({Readmitted:},"<>Yes")', "int")],
    [SP("Recorded as No =COUNTIF(…,\"No\")"), None, None, None, OUT('=COUNTIF({Readmitted:},"No")', "int")],
    [SP("Check"), None, None, None, OUT('=IF(@F5=@F6,"✔ every cell is Yes or No","✘ "&(@F5-@F6)&" cell(s) are neither: NOT counts them as not readmitted")', span=4)],
    [SP("Readmission rate"), None, None, None, OUT("=@F4/ROWS({Readmitted:})", "pct")],
], [
    ("Read @F2 for MSH-2005", "FALSE: readmitted, so NOT(…=\"Yes\") is FALSE"),
    ("Read @F4:@F8", f"{_ry} readmitted, {len(d) - _ry} not: {_ry / len(d):.1%}"),
    ("Delete {Readmitted@3} (the ward forgot to record it)", "@F5 still counts it as NOT readmitted; @F6 does not: ✘. Unknown is not No"),
    ("Type Yes in {Readmitted@3}", f"{_ry + 1} readmitted, {(_ry + 1) / len(d):.1%}: one missing entry hid a readmission"),
], reset="Reset: MSH-2005 in @F1; type No in {Readmitted@3}", dv=[("@F1", list(d.PatientID))],
    cf=[("@F7", '=LEFT(@F7,1)="✔"', "good"), ("@F7", '=LEFT(@F7,1)="✘"', "bad")])]

d = B("2.8.27")
_fb = ["no clicks", "0", "(blank)"]
_g227 = [[SP("IFERROR fallback"), None, None, None, IN("no clicks", span=2)],
         [None],
         [H("Campaign", span=3), None, None, H("Cost per click =IFERROR(Spend/Clicks, fallback)", span=3)]]
for k in range(1, len(d) + 1):
    _g227.append([OUT(f"=INDEX({{Campaign:}},{k})", span=3), None, None,
                  OUT(f'=IFERROR(INDEX({{Spend:}},{k})/INDEX({{Clicks:}},{k}),IF(@$F$1="0",0,IF(@$F$1="(blank)","","no clicks")))', "naira2", span=3)])
_a7, _b7 = 4, 3 + len(d)
_ok = d[d.Clicks > 0]
_cpc = _ok.Spend / _ok.Clicks
_g227 += [[None],
          [SP("Average cost per click"), None, None, None, OUT(f"=AVERAGE(@E{_a7}:@E{_b7})", "naira2")],
          [SP("Cheapest campaign"), None, None, None, OUT(f"=INDEX(@B{_a7}:@B{_b7},MATCH(MIN(@E{_a7}:@E{_b7}),@E{_a7}:@E{_b7},0))", span=3)]]
I["2.8.27"] = [LV("Choose the fallback: text, 0 or blank?", _g227, [
    ("Read the list with 'no clicks'", f"Average ₦{_cpc.mean():,.2f} over the {len(_ok)} campaigns with clicks; cheapest: {d.Campaign[_cpc.idxmin()]}"),
    ("Change @F1 to 0", f"The average falls to ₦{_cpc.sum() / len(d):,.2f} and the 'cheapest' campaign becomes {d.Campaign[(d.Clicks == 0).idxmax()]} at ₦0. A fallback of 0 is a lie that maths believes"),
    ("Change @F1 to (blank)", "Same answers as text: AVERAGE and MIN skip text and \"\""),
    ("Click a billboard row and delete IFERROR from the formula", "#DIV/0! appears, and the average and MIN break too: one error spreads"),
], reset="Reset: no clicks in @F1; Ctrl+Z any edited formula", dv=[("@F1", _fb)],
    cf=[(f"@E{_a7}:@E{_b7}", f"=@E{_a7}=0", "bad")])]

d = B("2.8.28")
_df = ["dddd", "ddd d mmm", "d mmmm yyyy", "dd/mm/yyyy"]
_nf = ["₦#,##0", "₦#,##0.00", "₦0.0,\"k\""]
I["2.8.28"] = [LV("Format codes playground", [
    [SP("Booking row"), None, None, None, IN(1, "int")],
    [SP("Date format code"), None, None, None, IN(_df[0], span=2)],
    [SP("Number format code"), None, None, None, IN(_nf[0], span=2)],
    [None],
    [SP("CheckIn (a real date)"), None, None, None, OUT("=INDEX({CheckIn:},@F1)", "date")],
    [SP("=TEXT(CheckIn, code)", text=True), None, None, None, OUT("=TEXT(@F5,@F2)", span=2)],
    [SP("Revenue (a real number)"), None, None, None, OUT("=INDEX({Revenue:},@F1)", "naira")],
    [SP("=TEXT(Revenue, code)", text=True), None, None, None, OUT("=TEXT(@F7,@F3)", span=2)],
    [SP("Label"), None, None, None, OUT('=INDEX({BookingID:},@F1)&" · "&@F6&" · "&@F8', span=4)],
    [None],
    [SP("=SUM(Revenue) vs =SUM(its TEXT)", text=True), None, None, None, OUT("=SUM(@F7)", "naira"), OUT("=SUM(@F8)", "naira")],
], [
    ("Read @F5:@F9", "The date becomes 'Sunday'; the number becomes '₦252,000': ready for a label"),
    ("Change @F2 through each code", "d = day number, ddd/dddd = day name, mmm/mmmm = month name, yyyy = year"),
    ("Change @F3 to ₦0.0,\"k\"", "Each comma at the end divides by 1,000: ₦252.0k"),
    ("Read @F11:@G11", "TEXT returns text: SUM sees 0. Keep the number for maths, use TEXT only for display"),
], reset=f"Reset: 1 in @F1; {_df[0]} in @F2; {_nf[0]} in @F3", dv=[("@F2", _df), ("@F3", _nf)],
    cf=[("@G11", "=@G11=0", "bad")])]
I["2.8.28"][0]["dv"] = [("@F2", _df), ("@F3", _nf)]

d = B("2.8.29")
_nm = "INDEX({Name:},MATCH(@F1,{StaffID:},0))"
_first = f'LEFT({_nm},FIND(" ",{_nm})-1)'
_last = f'MID({_nm},FIND(" ",{_nm})+1,50)'
_pat = ["first.last", "f.last", "first"]
I["2.8.29"] = [LV("Email builder: will two staff collide?", [
    [SP("Staff"), None, None, None, IN("EMP-305", span=2)],
    [SP("Pattern"), None, None, None, IN(_pat[0], span=2)],
    [SP("Domain"), None, None, None, IN("eteh.ng", span=2)],
    [None],
    [SP("Name"), None, None, None, OUT(f"={_nm}", span=2)],
    [SP("Display =CONCAT(Name, \" (\", Dept, \")\")"), None, None, None,
     OUT(f'=CONCAT({_nm}," (",INDEX({{Dept:}},MATCH(@F1,{{StaffID:}},0)),")")', span=3)],
    [SP("Email"), None, None, None,
     OUT(f'=LOWER(IF(@F2="first.last",{_first}&"."&{_last},IF(@F2="f.last",LEFT({_nm},1)&"."&{_last},{_first})))&"@"&@F3', span=4)],
    [SP("Staff with the same first name"), None, None, None,
     OUT(f'=COUNTIF({{Name:}},{_first}&" *")', "int")],
    [SP("Check"), None, None, None,
     OUT(f'=IF(AND(@F2="first",@F8>1),"✘ "&@F8&" staff would share this address","✔ unique")', span=4)],
], [
    ("Read @F5:@F7", "Bolaji Agu → bolaji.agu@eteh.ng; LOWER keeps emails consistent"),
    ("Change @F2 to first", "bolaji@eteh.ng, but Bolaji Okafor would get the same address: ✘"),
    ("Change @F1 to EMP-302 (Mfon Adeola)", "Mfon Bassey shares the first name: first.last is the safe pattern"),
    ("Change @F3 to your own company's domain", "CONCAT and & accept any text, including a cell"),
], reset="Reset: EMP-305 in @F1; first.last in @F2; eteh.ng in @F3", dv=[("@F1", list(d.StaffID)), ("@F2", _pat)],
    cf=[("@F9", '=LEFT(@F9,1)="✔"', "good"), ("@F9", '=LEFT(@F9,1)="✘"', "bad")])]

d = B("2.8.30")
_live = ", ".join(p for p, s_, r_ in zip(d.Product, d.Stock, d.ReorderLevel) if s_ < r_)
I["2.8.30"] = [LV("One line for the manager: static or live?", [
    [SP("Delimiter"), None, None, None, IN(", ", text=True, span=2)],
    [SP("ignore_empty"), None, None, None, IN("TRUE")],
    [None],
    [SP("From the typed ToReorder column"), None, None, None,
     OUT('=TEXTJOIN(@F1,@F2="TRUE",{ToReorder:})', span=5, wrap=True)],
    [SP("Live: =TEXTJOIN(…, IF(Stock<ReorderLevel, Product, \"\"))"), None, None, None,
     OUT('=TEXTJOIN(@F1,@F2="TRUE",IF({Stock:}<{ReorderLevel:},{Product:},""))', span=5, wrap=True, ans=_live, dyn=True)],
    [SP("Products to reorder"), None, None, None, OUT("=COUNTA({ToReorder:})", "int"),
     OUT('=SUMPRODUCT(--({Stock:}<{ReorderLevel:}))', "int")],
], [
    ("Read @F4:@F5", f"Both list {d.ToReorder.notna().sum()} products"),
    ("Change @F2 to FALSE", "Empty cells now leave ', ,' gaps in the typed list: TRUE skips blanks"),
    ("Change @F1 to ' | ' (type it with the spaces)", "The separator is any text"),
    (f"Set @F2 back to TRUE. Type 20 over {{Stock@3}} ({d.Product[2]})", f"Only the live line adds {d.Product[2]}: a typed column never updates itself"),
], reset=f"Reset: ', ' in @F1 (comma, space); TRUE in @F2; {d.Stock[2]} in {{Stock@3}}", dv=[("@F2", ["TRUE", "FALSE"])],
    heights={4: 34, 5: 34})]


# ---------------------------------------------------------------- 2.8B part 1 (text)
d = B("2.8.31")
_g231 = [[SP("n (characters to take)"), None, None, None, IN(5, "int")],
         [None],
         [H("Location", span=3), None, None, H("=LEFT(Location, n)", span=2, text=True), None, H("Up to the comma", span=2), None, H("Same?")]]
for k in range(1, len(d) + 1):
    r = len(_g231) + 1
    x = f"INDEX({{Location:}},{k})"
    _g231.append([OUT(f"={x}", span=3), None, None, OUT(f"=LEFT({x},@$F$1)", span=2), None,
                  OUT(f'=LEFT({x},FIND(",",{x})-1)', span=2), None, OUT(f'=IF(@E{r}=@G{r},"✔","✘")')])
_a31, _b31 = 4, 3 + len(d)
_area = [x.split(",")[0] for x in d.Location]
_best = max(range(1, 12), key=lambda n: sum(a == l[:n] for a, l in zip(_area, d.Location)))
_g231 += [[None], [SP("Rows a fixed n gets right"), None, None, None, OUT(f'=COUNTIF(@I{_a31}:@I{_b31},"✔")&" / {len(d)}"')],
          [SP("City code =LEFT(OrderCode, 3)", text=False), None, None, None, OUT("=LEFT({OrderCode@1},3)")]]
I["2.8.31"] = [LV("Find the n that works for every row (there isn't one)", _g231, [
    ("Read the Same? column at n = 5", f"{sum(a == l[:5] for a, l in zip(_area, d.Location))} / {len(d)}: right for 5-letter areas only"),
    ("Let the class call out other values of n; type each in @F1", f"No n beats {sum(a == l[:_best] for a, l in zip(_area, d.Location))} / {len(d)}: area names have different lengths"),
    ("Point at column G", "LEFT(text, FIND(\",\", text) − 1) adapts to each row: n comes from the data"),
    ("Read @F14", "City codes are always 3 letters, so a fixed LEFT(…, 3) is safe there"),
], reset="Reset: 5 in @F1", cf=[(f"@I{_a31}:@I{_b31}", f'=@I{_a31}="✔"', "good"), (f"@I{_a31}:@I{_b31}", f'=@I{_a31}="✘"', "bad")])]

d = B("2.8.32")
_cat = '{"E","G","H","F"}'
_catn = '{"Electronics","Groceries","Home","Fashion"}'
I["2.8.32"] = [LV("RIGHT: a category letter and a masked phone", [
    [SP("Order row"), None, None, None, IN(1, "int")],
    [SP("Or type a code"), None, None, None, IN(None, span=3)],
    [SP("Phone digits to show"), None, None, None, IN(4, "int")],
    [None],
    [SP("OrderCode"), None, None, None, OUT('=IF(@F2<>"",@F2,INDEX({OrderCode:},@F1))', span=3)],
    [SP("=RIGHT(code, 1)", text=True), None, None, None, OUT("=RIGHT(@F5,1)")],
    [SP("Category"), None, None, None, OUT(f'=IFERROR(INDEX({_catn},MATCH(@F6,{_cat},0)),"✘ unknown letter")', span=3)],
    [SP("Masked phone =REPT(\"*\", LEN − n) & RIGHT(phone, n)"), None, None, None,
     OUT('=REPT("*",LEN(INDEX({Phone:},@F1))-@F3)&RIGHT(INDEX({Phone:},@F1),@F3)', span=3)],
], [
    ("Read @F5:@F8", f"{d.OrderCode[0]}: E = Electronics; the phone shows only its last 4 digits"),
    ("Change @F1 to 2, then 4", "G = Groceries, F = Fashion: the letter always sits at the end"),
    ("Change @F3 to 2, then 7", "RIGHT(phone, n): n decides how much the report reveals"),
    ("Type LAG-2025-1009-EL in @F2 (a new two-letter category)", "RIGHT(…, 1) gives L: ✘. Fixed-length codes are what make RIGHT safe"),
], reset="Reset: 1 in @F1; delete @F2; 4 in @F3",
    cf=[("@F7", '=LEFT(@F7,1)="✘"', "bad")])]

d = B("2.8.33")
I["2.8.33"] = [LV("MID ruler: start here, take this many", [
    [SP("Order row"), None, None, None, IN(1, "int")],
    [SP("start"), None, None, None, IN(5, "int")],
    [SP("n"), None, None, None, IN(4, "int")],
    [None],
    [SP("Position"), None, None, None, OUT('=LEFT("123456789012345",LEN(INDEX({OrderCode:},@F1)))', "bar", span=4)],
    [SP("OrderCode"), None, None, None, OUT("=INDEX({OrderCode:},@F1)", "bar", span=4)],
    [SP("Taken"), None, None, None, OUT('=REPT(" ",@F2-1)&REPT("^",MIN(@F3,MAX(0,LEN(@F6)-@F2+1)))', "bar", span=4)],
    [None],
    [SP("=MID(code, start, n)", text=True), None, None, None, OUT("=MID(@F6,@F2,@F3)")],
    [SP("The formula"), None, None, None, OUT('="=MID(code, "&@F2&", "&@F3&")"', span=3)],
], [
    ("Read the ruler", "Year: start 5, take 4 → 2025. The ^ marks show exactly which characters MID takes"),
    ("Set @F2 to 10", "1001: the order number"),
    ("Set @F2 to 15, @F3 to 1", "The category letter: MID can do RIGHT's job when the position is known"),
    ("Set @F2 to 20", "Empty: a start past the end returns \"\", not an error"),
], reset="Reset: 1, 5, 4 in @F1:@F3")]

d = B("2.8.34")
_g234 = [[SP("Test a phone number"), None, None, None, IN("+234 803 555 1201", text=True, span=3)],
         [SP("LEN"), None, None, None, OUT("=LEN(@F1)", "int")],
         [SP("Digits only =LEN(SUBSTITUTE(SUBSTITUTE(…,\" \",\"\"),\"+\",\"\"))"), None, None, None,
          OUT('=LEN(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(@F1," ",""),"+",""),"-",""))', "int")],
         [SP("Verdict"), None, None, None,
          OUT('=IF(@F3=11,"✔ 11 digits",IF(AND(@F3=13,LEFT(SUBSTITUTE(@F1,"+",""),3)="234"),"✘ international: drop 234, add a 0","✘ "&@F3&" digits: check it"))', span=4)],
         [None],
         [H("Contact (· = space)", span=3), None, None, H("LEN"), H("LEN(TRIM)"), H("Extra spaces")]]
for k in range(1, len(d) + 1):
    r = len(_g234) + 1
    x = f"INDEX({{Contact:}},{k})"
    _g234.append([OUT(f'=SUBSTITUTE({x}," ","·")', span=3), None, None, OUT(f"=LEN({x})", "int"), OUT(f"=LEN(TRIM({x}))", "int"), OUT(f"=@E{r}-@F{r}", "int")])
_a34, _b34 = 7, 6 + len(d)
_ex = [len(x) - len(" ".join(x.split(" ")).strip()) for x in d.Contact]
I["2.8.34"] = [LV("LEN as a validator: phones and hidden spaces", _g234, [
    ("Read @F2:@F4", "+234 803 555 1201: 17 characters, 13 digits: an international number, not a local one"),
    ("Type 0803 555 120 in @F1", "✘ 10 digits: a digit is missing"),
    ("Type 0803-555-1201 in @F1", "✔ 11: the hyphens are removed before counting"),
    ("Read the Extra spaces column", "LEN counts spaces too: the first contact carries 4 invisible characters"),
], reset="Reset: type +234 803 555 1201 in @F1",
    cf=[("@F4", '=LEFT(@F4,1)="✔"', "good"), ("@F4", '=LEFT(@F4,1)="✘"', "bad"), (f"@G{_a34}:@G{_b34}", f"=@G{_a34}>0", "bad")])]

d = B("2.8.35")
I["2.8.35"] = [LV("FIND: position, case and the start argument", [
    [SP("Find what"), None, None, None, IN(".", text=True)],
    [SP("In the email of row"), None, None, None, IN(1, "int")],
    [SP("Start searching at"), None, None, None, IN(1, "int")],
    [None],
    [SP("Email"), None, None, None, OUT("=INDEX({Email:},@F2)", span=3)],
    [SP("=FIND(find, email, start)", text=True), None, None, None, OUT('=IFERROR(FIND(@F1,@F5,@F3),"#VALUE!: not found")', span=3)],
    [SP("Text before it"), None, None, None, OUT('=IFERROR(LEFT(@F5,FIND(@F1,@F5,@F3)-1),"")', span=3)],
], [
    ("Read @F6:@F7", f"The first '.' in {d.Email[0]} is at {d.Email[0].find('.') + 1}: the first name is everything before it"),
    (f"Change @F3 to {d.Email[0].find('.') + 2}", f"{d.Email[0].find('.', d.Email[0].find('.') + 1) + 1}: start skips past the first dot to find the second"),
    ("Set @F3 back to 1. Type gmail in @F1", "Not found: the email says GMAIL. FIND is case-sensitive"),
    ("Type @ in @F1", f"{d.Email[0].find('@') + 1}: the username is LEFT(email, FIND(\"@\", email) − 1)"),
], reset="Reset: . in @F1; 1 in @F2; 1 in @F3")]

d = B("2.8.36")
_g236 = [[SP("Search for"), None, None, None, IN("gmail", text=True, span=2)],
         [None],
         [H("Email", span=3), None, None, H("FIND finds it?"), H("SEARCH finds it?", span=2)]]
for k in range(1, len(d) + 1):
    x = f"INDEX({{Email:}},{k})"
    _g236.append([OUT(f"={x}", span=3), None, None, OUT(f'=IF(ISNUMBER(FIND(@$F$1,{x})),"✔","—")'),
                  OUT(f'=IF(ISNUMBER(SEARCH(@$F$1,{x})),"✔","—")', span=2)])
_a36, _b36 = 4, 3 + len(d)
_g236 += [[None], [SP("Matches"), None, None, None, OUT(f'=COUNTIF(@E{_a36}:@E{_b36},"✔")', "int"), OUT(f'=COUNTIF(@F{_a36}:@F{_b36},"✔")', "int")]]
I["2.8.36"] = [LV("FIND vs SEARCH on the same list", _g236, [
    ("Read the counts for gmail", f"FIND {sum('gmail' in e for e in d.Email)}, SEARCH {sum('gmail' in e.lower() for e in d.Email)}: SEARCH ignores case, so GMAIL counts"),
    ("Type y?hoo in @F1", f"SEARCH: {sum('yahoo' in e.lower() for e in d.Email)} (? = any one character); FIND treats ? literally: 0"),
    ("Type eteh.ng in @F1", "Our own staff: the same in both because the case already matches"),
    ("Ask: when would you WANT FIND?", "When case matters, e.g. telling the code 'Ab' from 'AB'"),
], reset="Reset: gmail in @F1",
    cf=[(f"@E{_a36}:@F{_b36}", f'=@E{_a36}="✔"', "good")])]

d = B("2.8.37")
I["2.8.37"] = [LV("SUBSTITUTE: every copy, or just one?", [
    [SP("Order row"), None, None, None, IN(1, "int")],
    [SP("Old text"), None, None, None, IN("-", text=True)],
    [SP("New text"), None, None, None, IN("/", text=True)],
    [SP("Which copy (blank = all)"), None, None, None, IN(None, "int")],
    [None],
    [SP("OrderCode"), None, None, None, OUT("=INDEX({OrderCode:},@F1)", span=3)],
    [SP("Result"), None, None, None, OUT('=IF(@F4="",SUBSTITUTE(@F6,@F2,@F3),SUBSTITUTE(@F6,@F2,@F3,@F4))', span=3)],
    [SP("Copies of the old text =(LEN − LEN(SUBSTITUTE(…,old,\"\")))/LEN(old)"), None, None, None,
     OUT('=(LEN(@F6)-LEN(SUBSTITUTE(@F6,@F2,"")))/LEN(@F2)', "int")],
], [
    ("Read @F6:@F8", "Every - becomes /: LAG/2025/1001/E; there are 3 dashes"),
    ("Type 3 in @F4", "Only the 3rd dash changes: LAG-2025-1001/E. The 4th argument picks one copy"),
    ("Delete @F4. Type 2025 in @F2 and FY25 in @F3", "Any text can be swapped, not just one character"),
    ("Type - in @F2 and leave @F3 empty", "The dashes vanish: SUBSTITUTE with \"\" deletes"),
], reset="Reset: 1 in @F1; - in @F2; / in @F3; delete @F4", heights={8: 30})]

d = B("2.8.38")
_g238 = [[SP("start"), None, None, None, IN(6, "int")],
         [SP("n (characters to overwrite)"), None, None, None, IN(3, "int")],
         [SP("new text"), None, None, None, IN("***", text=True)],
         [None],
         [H("Phone", span=3), None, None, H("=REPLACE(phone, start, n, new)", span=3, text=True)]]
for k in range(1, len(d) + 1):
    x = f"INDEX({{Phone:}},{k})"
    _g238.append([OUT(f"={x}", "bar", span=3), None, None, OUT(f"=REPLACE({x},@$F$1,@$F$2,@$F$3)", "bar", span=3)])
_a38, _b38 = 6, 5 + len(d)
_g238 += [[None], [SP("Same length as the original?"), None, None, None,
                   OUT(f'=IF(LEN(@E{_a38})=LEN(@B{_a38}),"✔ the layout is kept","✘ "&(LEN(@E{_a38})-LEN(@B{_a38}))&" character(s) longer or shorter")', span=4)]]
I["2.8.38"] = [LV("Design the mask before sharing the report", _g238, [
    ("Read the masked column", "0803 *** 1201: the middle block hidden, network and last digits kept"),
    ("Change @F2 to 4", "The space after 555 is eaten too: REPLACE overwrites by position, not by meaning"),
    ("Change @F1 to 1, @F2 to 4 and @F3 to ****", "**** 555 1201: the network prefix hidden instead. The mask decides what leaks"),
    ("Change @F3 to * (one star for four characters)", "✘ 3 characters shorter: keep n and the new text the same length when the layout matters"),
], reset="Reset: 6, 3, *** in @F1:@F3",
    cf=[(f"@F{_b38 + 2}", f'=LEFT(@F{_b38 + 2},1)="✔"', "good"), (f"@F{_b38 + 2}", f'=LEFT(@F{_b38 + 2},1)="✘"', "bad")])]

d = B("2.8.39")
I["2.8.39"] = [LV("TRIM visualiser, and the space TRIM cannot see", [
    [SP("Contact row"), None, None, None, IN(1, "int")],
    [SP("Or type / build your own"), None, None, None, IN(None, span=3)],
    [None],
    [SP("Raw (· = normal space)"), None, None, None, OUT('=SUBSTITUTE(IF(@F2<>"",@F2,INDEX({Contact:},@F1))," ","·")', span=3)],
    [SP("=TRIM(raw)", text=True), None, None, None, OUT('=SUBSTITUTE(TRIM(IF(@F2<>"",@F2,INDEX({Contact:},@F1)))," ","·")', span=3)],
    [SP("LEN before / after"), None, None, None, OUT('=LEN(IF(@F2<>"",@F2,INDEX({Contact:},@F1)))', "int"),
     OUT('=LEN(TRIM(IF(@F2<>"",@F2,INDEX({Contact:},@F1))))', "int")],
    [SP("Non-breaking spaces (CHAR(160)) left"), None, None, None,
     OUT('=LEN(IF(@F2<>"",@F2,INDEX({Contact:},@F1)))-LEN(SUBSTITUTE(IF(@F2<>"",@F2,INDEX({Contact:},@F1)),CHAR(160),""))', "int")],
], [
    ("Read @F4:@F6", f"'{d.Contact[0]}': {len(d.Contact[0])} characters become {len(' '.join(d.Contact[0].split()))}: outside spaces gone, the double inside space squeezed"),
    ("Change @F1 to 4", "hauwa··bello becomes hauwa·bello"),
    ("In @F2 type =\"ngozi\"&CHAR(160)&\"eze \" and press Enter", "@F7 = 1: the web-page space survives TRIM. Fix: TRIM(SUBSTITUTE(x, CHAR(160), \" \"))"),
], reset="Reset: 1 in @F1; delete @F2", cf=[("@F7", "=@F7>0", "bad")])]

d = B("2.8.40")
_k40 = next(i + 1 for i, x in enumerate(d.Contact) if "\n" in x)
_x40 = d.Contact[_k40 - 1]
I["2.8.40"] = [LV("A line break inside a cell: CLEAN or SUBSTITUTE?", [
    [SP("Contact row"), None, None, None, IN(_k40, "int")],
    [SP("Or make your own (Alt+Enter between words)"), None, None, None, IN(None, span=3)],
    [None],
    [SP("Raw"), None, None, None, OUT('=IF(@F2<>"",@F2,INDEX({Contact:},@F1))', span=3, wrap=True)],
    [SP("Contains a line break?"), None, None, None, OUT('=IF(ISNUMBER(FIND(CHAR(10),@F4)),"yes: CHAR(10)","no")')],
    [SP("=CLEAN(raw)", text=True), None, None, None, OUT("=CLEAN(@F4)", span=3)],
    [SP("=TRIM(SUBSTITUTE(raw, CHAR(10), \" \"))", text=True), None, None, None, OUT('=TRIM(SUBSTITUTE(@F4,CHAR(10)," "))', span=3)],
    [SP("LEN raw / CLEAN / SUBSTITUTE"), None, None, None, OUT("=LEN(@F4)", "int"), OUT("=LEN(@F6)", "int"), OUT("=LEN(@F7)", "int")],
], [
    ("Read @F4:@F7", f"'{_x40.replace(chr(10), ' ↵ ')}': CLEAN removes the break but glues the words ({_x40.replace(chr(10), '')}); SUBSTITUTE with a space keeps them apart"),
    ("Change @F1 to 1", "No break: CLEAN changes nothing, and LEN shows the spaces it ignores"),
    ("In @F2 type Ngozi, press Alt+Enter, type Eze, press Enter", "Your own line break: the same fix applies"),
], reset=f"Reset: {_k40} in @F1; delete @F2", heights={4: 32})]


# ---------------------------------------------------------------- 2.8B part 2
_q241 = [("  adaeze  okafor ", "No"), ("o'neil ibe", "No"), ("chief obi ii", "Yes"), ("mcdonald eze", "Yes"),
         ("UNILAG alumni", "Yes"), ("12b allen avenue", "No")]
_g241 = [[H("Raw", span=3), None, None, H("=PROPER(TRIM(raw))", span=2, text=True), None, H("Fix by hand?"), H("", span=2)]]
for i, (x, a) in enumerate(_q241, 2):
    _g241.append([C(x.replace(" ", "·"), span=3), None, None, OUT(f'=PROPER(TRIM(SUBSTITUTE(@B{i},"·"," ")))', span=2), None, IN(None),
                  OUT(f'=IF(@G{i}="","",IF(@G{i}="{a}","✔","✘"))', span=2, ans="")])
_n241 = len(_q241) + 1
_g241 += [[None], [SP("Score"), None, None, None, OUT(f'=COUNTIF(@H2:@H{_n241},"✔")&" / {len(_q241)}"', ans=f"0 / {len(_q241)}")]]
I["2.8.41"] = [LV("PROPER's surprises: vote on each result", _g241, [
    ("For each row the class decides: is PROPER's result good enough, or does it need a hand fix? Pick in column G", "✔ / ✘ appears"),
    ("Discuss the ✘ rows", "Row 1 is fine: TRIM removes the spaces before PROPER sees them. 'Ii' should be II; 'Mcdonald' should be McDonald; 'Unilag' loses the acronym"),
    ("Point at 'O'Neil Ibe' and '12B Allen Avenue'", "PROPER capitalises after an apostrophe or a digit, which is right here"),
    ("Ask: when is PROPER safe?", "For ordinary names and places; keep a short list of exceptions for acronyms and Mc/Mac names"),
], reset=f"Reset: select @G2:@G{_n241} and press Delete", dv=[(f"@G2:@G{_n241}", ["Yes", "No"])],
    cf=[(f"@H2:@H{_n241}", '=@H2="✔"', "good"), (f"@H2:@H{_n241}", '=@H2="✘"', "bad")])]

d = B("2.8.42")
_g242 = [[SP("Apply UPPER"), None, None, None, IN("Yes")],
         [None],
         [H("Contact", span=3), None, None, H("Customer code", span=2), None, H("City code", span=2)]]
for k in range(1, len(d) + 1):
    x = f"INDEX({{Contact:}},{k})"
    loc = f"INDEX({{Location:}},{k})"
    code = f'LEFT(SUBSTITUTE(TRIM({x}),CHAR(10)," "),3)&"-"&TEXT({k},"000")'
    city = f'LEFT(TRIM(MID({loc},FIND(",",{loc})+1,50)),3)'
    _g242.append([OUT(f'=SUBSTITUTE({x},CHAR(10)," ")', span=3), None, None,
                  OUT(f'=IF(@$F$1="Yes",UPPER({code}),{code})', "bar", span=2), None,
                  OUT(f'=IF(@$F$1="Yes",UPPER({city}),{city})', "bar", span=2)])
I["2.8.42"] = [LV("Code builder: UPPER makes codes consistent", _g242, [
    ("Read the codes", "ADA-001, BAB-002, CHI-003 …: every code in the same shape"),
    ("Change @F1 to No", "ada-001, BAB-002, chi-003: the codes copy whatever case the clerk typed. 'ada' and 'ADA' look like different customers in reports"),
    ("Back to Yes. Read the City codes", "LAG, IBA, ABU …: built from the text after the comma, then UPPER"),
], reset="Reset: Yes in @F1", dv=[("@F1", ["Yes", "No"])])]

d = B("2.8.43")
_em = list(d.Email)
I["2.8.43"] = [LV("Sign-up check: is this email already registered?", [
    [SP("New sign-up email"), None, None, None, IN("adaeze.okafor@gmail.com", text=True, span=3)],
    [None],
    [SP("Exact (case-sensitive) matches, like many databases"), None, None, None,
     OUT("=SUMPRODUCT(--EXACT({Email:},@F1))", "int", ans=sum(e == "adaeze.okafor@gmail.com" for e in _em))],
    [SP("Matches after LOWER on both sides"), None, None, None,
     OUT("=SUMPRODUCT(--(LOWER({Email:})=LOWER(@F1)))", "int", ans=sum(e.lower() == "adaeze.okafor@gmail.com" for e in _em))],
    [SP("Verdict"), None, None, None,
     OUT('=IF(@F4>0,IF(@F3=0,"✘ a database would create a DUPLICATE account","✔ already registered"),"✔ new customer")', span=4,
         ans="✘ a database would create a DUPLICATE account")],
    [SP("Store it as =LOWER(TRIM(email))", text=False), None, None, None, OUT("=LOWER(TRIM(@F1))", span=3)],
], [
    ("Read @F3:@F5", "Adaeze is already on file as Adaeze.Okafor@GMAIL.com; a case-sensitive system sees a different email"),
    ("Type Adaeze.Okafor@GMAIL.com in @F1 (exactly as stored)", "Both counts are 1: ✔ already registered"),
    ("Type ngozi.eze@gmail.com", "✔ new customer"),
    ("Point at @F6", "Store every email with LOWER(TRIM()) at entry and the duplicate never happens"),
], reset="Reset: type adaeze.okafor@gmail.com in @F1",
    cf=[("@F5", '=LEFT(@F5,1)="✔"', "good"), ("@F5", '=LEFT(@F5,1)="✘"', "bad")])]

d = B("2.8.44")
_g244 = [[SP("Try a text amount"), None, None, None, IN("₦1,200", text=True)],
         [SP("=VALUE(it)", text=True), None, None, None, OUT('=IFERROR(VALUE(@F1),"✘ VALUE cannot read it: strip the ₦ first")', "#,##0", span=4)],
         [None],
         [H("Amount_text", span=2), None, H("Is a number?"), H("=VALUE()", text=True), H("=--text", text=True)]]
for k in range(1, len(d) + 1):
    x = f"INDEX({{Amount_text:}},{k})"
    _g244.append([OUT(f"={x}", span=2), None, OUT(f"=ISNUMBER({x})"), OUT(f"=VALUE({x})", "#,##0"),
                  OUT(f"=--{x}", "#,##0", **({"ans": float(d.Amount_text[k - 1].replace(",", ""))} if "," in d.Amount_text[k - 1] else {}))])
_a44, _b44 = 5, 4 + len(d)
_tot44 = sum(float(x.replace(",", "")) for x in d.Amount_text)
_g244 += [[None], [SP("=SUM(Amount_text)", text=True), None, None, None, OUT("=SUM({Amount_text:})", "#,##0")],
          [SP("=SUM of the VALUE column", text=True), None, None, None, OUT(f"=SUM(@E{_a44}:@E{_b44})", "#,##0")]]
I["2.8.44"] = [LV("Text that looks like money", _g244, [
    ("Read @F2", "₦1,200 fails: VALUE understands commas and decimals, not currency signs"),
    ("Type =SUBSTITUTE(\"₦1,200\",\"₦\",\"\") in @F1", "1,200 now converts: strip the symbol, then VALUE"),
    ("Read the table and the two sums", f"Every Is a number? is FALSE, so SUM gives 0; the VALUE column adds to {_tot44:,.0f}. 0045 becomes 45 and 3,200 becomes 3200"),
    ("Point at the --text column", "Two minus signs do the same job as VALUE, a common shortcut"),
], reset="Reset: type ₦1,200 in @F1", cf=[(f"@D{_a44}:@D{_b44}", f"=@D{_a44}=FALSE", "bad"), (f"@F{_b44 + 2}", f"=@F{_b44 + 2}=0", "bad")])]

d = B("2.8.45")
_dl45 = ["@", ".", "_"]
_g245 = [[SP("Delimiter"), None, None, None, IN("@", text=True)],
         [SP("If it is missing, show"), None, None, None, IN("(whole email)")],
         [SP("Microsoft 365 formula"), None, None, None, OUT('="=TEXTBEFORE(email, """&@F1&""", , , , """&@F2&""")"', span=4)],
         [None],
         [H("Email", span=3), None, None, H("Excel 2021: =LEFT(email, FIND(delim, email) − 1)", span=3, text=True)]]
for k in range(1, len(d) + 1):
    x = f"INDEX({{Email:}},{k})"
    _g245.append([OUT(f"={x}", span=3), None, None,
                  OUT(f'=IFERROR(LEFT({x},FIND(@$F$1,{x})-1),IF(@$F$2="(whole email)",{x},IF(@$F$2="(error)",NA(),"")))', span=3)])
I["2.8.45"] = [LV("TEXTBEFORE, the Excel 2021 way", _g245, [
    ("Read the right column with @", "Usernames: everything before the @"),
    ("Change @F1 to .", "First names for most rows; b.adeyemi gives just b, and ifeoma_obi has no dot, so the whole email shows"),
    ("Change @F1 to _ and @F2 to (error)", "Only one row has an underscore; the rest show #N/A, as TEXTBEFORE does without if_not_found"),
    ("Point at @F3", "In Microsoft 365 one function does it; in Excel 2021 LEFT + FIND + IFERROR do the same"),
], reset="Reset: @ in @F1; (whole email) in @F2", dv=[("@F1", _dl45), ("@F2", ["(whole email)", "(blank)", "(error)"])])]

d = B("2.8.46")
_free = '{"gmail.com","yahoo.com","outlook.com"}'
_g246 = [[H("Email", span=3), None, None, H("Domain =LOWER(MID(…))", span=2), None, H("Type")]]
for k in range(1, len(d) + 1):
    r = len(_g246) + 1
    x = f"INDEX({{Email:}},{k})"
    _g246.append([OUT(f"={x}", span=3), None, None, OUT(f'=LOWER(MID({x},FIND("@",{x})+1,100))', span=2), None,
                  OUT(f'=IF(ISNUMBER(MATCH(@E{r},{_free},0)),"free","company")')])
_b46 = 1 + len(d)
_dom = [e.split("@")[1].lower() for e in d.Email]
_g246 += [[None], [SP("Domain"), None, None, None, IN("gmail.com", text=True, span=2)],
          [SP("Users on it"), None, None, None, OUT(f"=COUNTIF(@E2:@E{_b46},@F{_b46 + 2})", "int")],
          [SP("Company addresses"), None, None, None, OUT(f'=COUNTIF(@G2:@G{_b46},"company")', "int")]]
I["2.8.46"] = [LV("TEXTAFTER the Excel 2021 way: who uses which provider?", _g246, [
    ("Read the Domain column", "MID from one after the @, LOWER so GMAIL.com and gmail.com count together"),
    ("Read the counts", f"gmail.com {_dom.count('gmail.com')}, company addresses {sum(x == 'eteh.ng' for x in _dom)}"),
    (f"Change @F{_b46 + 2} to yahoo.com, then eteh.ng", f"{_dom.count('yahoo.com')} and {_dom.count('eteh.ng')}"),
    ("Ask: why would marketing care?", "Free addresses bounce less but change more often; company addresses tie a lead to an employer"),
], reset=f"Reset: gmail.com in @F{_b46 + 2}", dv=[(f"@F{_b46 + 2}", sorted(set(_dom)))])]

import datetime as _dt2
_today = _dt2.date.today()
I["2.8.47"] = [LV("Live date or frozen date?", [
    [SP("Deadline"), None, None, None, IN("=DATE(2026,12,31)", "date")],
    [SP("Live =TODAY()", text=False), None, None, None, OUT("=TODAY()", "date", ans=_today)],
    [SP("Frozen: press Ctrl+; here"), None, None, None, IN(None, "date")],
    [None],
    [SP("Days left (live)"), None, None, None, OUT("=@F1-@F2", "int", ans=(_dt2.date(2026, 12, 31) - _today).days)],
    [SP("Days left (frozen)"), None, None, None, OUT('=IF(@F3="","",@F1-@F3)', "int", ans="")],
    [SP("Working days left =NETWORKDAYS(TODAY(), deadline)"), None, None, None, OUT("=NETWORKDAYS(@F2,@F1)", "int", ans="")],
], [
    ("Read @F2 and @F5", "TODAY() is the computer's date: open the file tomorrow and both change"),
    ("Click @F3 and press Ctrl+; then Enter", "Today's date typed as a value: it never changes"),
    ("Ask: which belongs on an invoice, which on a countdown?", "Invoice date: frozen. Days to the exam: live"),
    ("Change @F1 to your next class date", "The countdown follows; working days skip weekends"),
], reset="Reset: delete @F3; =DATE(2026,12,31) in @F1")]

I["2.8.48"] = [LV("NOW() ticks; Ctrl+Shift+; does not", [
    [SP("Class started at"), None, None, None, IN(0.375, "time")],
    [SP("=NOW()", text=True), None, None, None, OUT("=NOW()", "dt", ans=_dt2.datetime.now().replace(microsecond=0))],
    [SP("Time part =NOW()−TODAY()", text=False), None, None, None, OUT("=NOW()-TODAY()", "time", ans="")],
    [SP("Minutes since class started"), None, None, None, OUT("=ROUND((@F3-@F1)*1440,0)", "int", ans="")],
    [SP("Stamp: press Ctrl+; Space Ctrl+Shift+; here"), None, None, None, IN(None, "dt")],
], [
    ("Read @F2:@F4", "Date and time together; the decimal part is the time of day"),
    ("Type the real start time of today's class in @F1 (e.g. 10:30)", "@F4 counts the minutes since then"),
    ("Press F9 a few times", "@F2:@F4 move: NOW recalculates on every change in the workbook"),
    ("In @F5 press Ctrl+; then Space then Ctrl+Shift+; then Enter", "A frozen date-and-time stamp for a log"),
    ("Ask: where does NOW belong?", "Dashboards that say 'as at'. Never in a record that must not change"),
], reset="Reset: delete @F5; type 09:00 in @F1")]

d = B("2.8.49")
I["2.8.49"] = [LV("DATE builder: what happens with month 13 or day 0?", [
    [SP("Year"), None, None, None, IN(2025, "int")],
    [SP("Month"), None, None, None, IN(6, "int")],
    [SP("Day"), None, None, None, IN(9, "int")],
    [None],
    [SP("=DATE(year, month, day)", text=True), None, None, None, OUT("=DATE(@F1,@F2,@F3)", "date")],
    [SP("Weekday =TEXT(date, \"dddd\")"), None, None, None, OUT('=TEXT(@F5,"dddd")')],
    [SP("Exams on that date"), None, None, None, OUT("=SUMPRODUCT(({Year:}=YEAR(@F5))*({Month:}=MONTH(@F5))*({Day:}=DAY(@F5)))", "int")],
], [
    ("Read @F5:@F7", "9 June 2025, a Monday, with CSC 201 on it"),
    ("Change @F2 to 13", "9 January 2026: month 13 rolls into the next year"),
    ("Set @F2 to 7 and @F3 to 0", "30 June 2025: day 0 is the last day of the month before. A clean month-end trick"),
    ("Set @F2 to 2 and @F3 to 29", "1 March 2025: 2025 is not a leap year, so DATE rolls forward. Try 2024"),
], reset="Reset: 2025, 6, 9 in @F1:@F3")]

d = B("2.8.50")
_u50 = ["y", "m", "d", "ym", "md", "yd"]
_h50 = "INDEX({HireDate:},MATCH(@F1,{Name:},0))"
I["2.8.50"] = [LV("DATEDIF units: years, months, and what is left over", [
    [SP("Staff member"), None, None, None, IN("Precious Ekanem", span=2)],
    [SP("As at"), None, None, None, IN("=DATE(2025,6,30)", "date")],
    [SP("Unit"), None, None, None, IN("y", text=True)],
    [None],
    [SP("Hired"), None, None, None, OUT(f"={_h50}", "date")],
    [SP("=DATEDIF(hired, as_at, unit)", text=True), None, None, None, OUT(f"=DATEDIF(@F5,@F2,@F3)", "int")],
    [SP("Service, in words"), None, None, None,
     OUT('=DATEDIF(@F5,@F2,"y")&" years, "&DATEDIF(@F5,@F2,"ym")&" months, "&DATEDIF(@F5,@F2,"md")&" days"', span=4)],
], [
    ("Read @F5:@F7", "Hired 14 Jan 2020: 5 complete years"),
    ("Change @F3 to m, then d", "Total months and total days since hiring"),
    ("Change @F3 to ym, then md", "What is left after the whole years (ym) and after the whole months (md): the pieces of @F7"),
    ("Change @F2 to 01/01/2019 (before the hire date)", "#NUM!: DATEDIF needs start ≤ end"),
], reset="Reset: Precious Ekanem in @F1; =DATE(2025,6,30) in @F2; y in @F3", dv=[("@F1", {"validate": "list", "source": "={Name:}"}), ("@F3", _u50)])]


# ---------------------------------------------------------------- 2.8B part 3: dates, lookups, dynamic arrays
import numpy as _np
_one = _np.timedelta64(1, "D")
_abs = lambda f, k=1: f"${{{k}:{f}}}${{{k}:1}}:${{{k}:{f}}}${{{k}:n}}"        # absolute data range, safe inside CF
_xk = lambda v: (0, v, "") if isinstance(v, (int, float)) and not isinstance(v, bool) else (1, 0, str(v).lower())
_D = lambda x: _dt2.date.fromisoformat(str(x)[:10])

d = B("2.8.51")
_terms = ["End of this month", "End of next month", "30 days after order"]
_o51 = _D(d.OrderDate[0])
I["2.8.51"] = [LV("Invoice due dates: EOMONTH vs adding a month by hand", [
    [SP("Order row (1–12)"), None, None, None, IN(1, "int")],
    [SP("Payment terms"), None, None, None, IN("End of next month", span=3)],
    [SP("Or type any order date"), None, None, None, IN(None, "date")],
    [None],
    [SP("Order date"), None, None, None, OUT('=IF(@F3<>"",@F3,INDEX({OrderDate:},@F1))', "date")],
    [SP("Due date"), None, None, None,
     OUT('=IF(@F2="End of this month",EOMONTH(@F5,0),IF(@F2="End of next month",EOMONTH(@F5,1),@F5+30))', "date")],
    [SP("First day of the order month =EOMONTH(date,−1)+1", text=False), None, None, None, OUT("=EOMONTH(@F5,-1)+1", "date")],
    [SP("Days the customer gets"), None, None, None, OUT("=@F6-@F5", "int")],
    [None],
    [SP("By hand: =DATE(YEAR(d), MONTH(d)+1, DAY(d))", text=False), None, None, None, OUT("=DATE(YEAR(@F5),MONTH(@F5)+1,DAY(@F5))", "date")],
    [SP("Same month as EOMONTH(d,1)?"), None, None, None,
     OUT('=IF(MONTH(@F10)=MONTH(EOMONTH(@F5,1)),"✔ same month","✘ jumped into "&TEXT(@F10,"mmmm"))', span=3)],
], [
    ("Read @F5:@F8", f"Order of {_o51:%d %b %Y}, due {_D(_dt2.date(2025, 2, 28)):%d %b %Y}: the end of next month, whatever the month length"),
    ("Change @F2 through the three terms", "31 Jan, 28 Feb, then 1 Feb: '30 days' is not the same as 'end of month'"),
    ("Type 31-Jan-2025 in @F3. Read @F10:@F11", "EOMONTH says 28 Feb; DATE(…, month+1, 31) has no 31 Feb, so it rolls to 3 March: ✘"),
    ("Type 31-Jan-2024 in @F3", "Leap year: EOMONTH gives 29 Feb 2024, with no extra work"),
], reset="Reset: 1 in @F1; End of next month in @F2; delete @F3",
    dv=[("@F1", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": len(d)}), ("@F2", _terms)],
    cf=[("@F11", '=LEFT(@F11,1)="✔"', "good"), ("@F11", '=LEFT(@F11,1)="✘"', "bad")], ok_empty=["F3"])]

d, _hol = B("2.8.52", 1), B("2.8.52", 2)
_hd = [_np.datetime64(_D(x)) for x in _hol.Date]
def _nwd(s, e, hol=()):
    return int(_np.busday_count(_np.datetime64(_D(s)), _np.datetime64(_D(e)) + _one, holidays=list(hol)))
_g252 = [[SP("Count public holidays?"), None, None, None, IN("Yes")],
         [None],
         [H("Holiday", span=3), None, None, H("Date", span=2)]]
for k in range(1, len(_hol) + 1):
    _g252.append([OUT(f"=INDEX({{2:Holiday:}},{k})", span=3), None, None, OUT(f"=INDEX({{2:Date:}},{k})", "date", span=2)])
_hr0, _hr1 = 4, 3 + len(_hol) + 2
_g252 += [[C("Add a holiday", span=3), None, None, IN(None, "date", span=2)],
          [C("Add a holiday", span=3), None, None, IN(None, "date", span=2)],
          [None],
          [H("AppID"), H("Type", span=2), None, H("Target"), H("Calendar days"), H("Working days"), H("Met?")]]
_a52 = len(_g252) + 1
_met_y, _met_n = 0, 0
for k, x in enumerate(d.itertuples(), 1):
    r = len(_g252) + 1
    s, e = f"INDEX({{1:Submitted:}},{k})", f"INDEX({{1:Completed:}},{k})"
    wy = _nwd(x.Submitted, x.Completed, _hd)
    _met_y += wy <= x.TargetDays
    _met_n += _nwd(x.Submitted, x.Completed) <= x.TargetDays
    _g252.append([OUT(f"=INDEX({{1:AppID:}},{k})"), OUT(f"=INDEX({{1:Type:}},{k})", span=2), None, OUT(f"=INDEX({{1:TargetDays:}},{k})", "int"),
                  OUT(f"={e}-{s}", "int"),
                  OUT(f'=IF(@$F$1="Yes",NETWORKDAYS({s},{e},@$E${_hr0}:@$E${_hr1}),NETWORKDAYS({s},{e}))', "int", ans=wy),
                  OUT(f'=IF(@G{r}<=@E{r},"✔","✘")', ans="✔" if wy <= x.TargetDays else "✘")])
_b52 = len(_g252)
_g252 += [[None], [SP("Applications that met the target"), None, None, None,
                   OUT(f'=COUNTIF(@H{_a52}:@H{_b52},"✔")&" of {len(d)}"', ans=f"{_met_y} of {len(d)}")]]
_eid = [_np.datetime64("2025-03-31"), _np.datetime64("2025-04-01")]
_r8111 = d.iloc[0]
assert _nwd(_r8111.Submitted, _r8111.Completed, _hd) == 23 and _nwd(_r8111.Submitted, _r8111.Completed, _hd + _eid) == 21
_flip = [x.AppID for x in d.itertuples() if (_nwd(x.Submitted, x.Completed) <= x.TargetDays) != (_nwd(x.Submitted, x.Completed, _hd) <= x.TargetDays)]
I["2.8.52"] = [LV("SLA checker: did each application meet its working-day target?", _g252, [
    ("Read the Met count", f"{_met_y} of {len(d)}: working days run from submission to completion, weekends and holidays left out"),
    ("Change @F1 to No", f"{_met_n} of {len(d)}: {' and '.join(_flip)} now show ✘. Easter and Workers' Day are counted as working days"),
    ("Back to Yes. Type 31-Mar-2025 and 01-Apr-2025 in the two Add a holiday cells (the Eid-el-Fitr holidays)",
     f"APP-8111 drops from 23 to 21 working days: ✔. {_met_y + 1} of {len(d)}"),
    ("Compare Calendar days with Working days for the C of O rows", "Calendar days overstate the work by two days in every seven"),
], reset=f"Reset: Yes in @F1; delete @E{_hr1 - 1}:@E{_hr1}", dv=[("@F1", ["Yes", "No"])],
    cf=[(f"@H{_a52}:@H{_b52}", f'=@H{_a52}="✘"', "bad"), (f"@H{_a52}:@H{_b52}", f'=@H{_a52}="✔"', "good")],
    ok_empty=[f"E{_hr1 - 1}", f"E{_hr1}"])]

d = B("2.8.53", 1)
def _wd(s, n, hol=()):
    return _np.busday_offset(_np.datetime64(_D(s)), n, roll="backward", holidays=list(hol)).astype(object)
_x53 = d[d.AppID == "APP-8114"].iloc[0]
_due_y, _due_n = _wd(_x53.Submitted, _x53.TargetDays, _hd), _wd(_x53.Submitted, _x53.TargetDays)
_x22 = d[d.AppID == "APP-8122"].iloc[0]; _x25 = d[d.AppID == "APP-8125"].iloc[0]
_lk = lambda f: f"INDEX({{1:{f}:}},MATCH(@F1,{{1:AppID:}},0))"
_g253 = [[SP("Application"), None, None, None, IN("APP-8114", span=2)],
         [SP("Count public holidays?"), None, None, None, IN("Yes")],
         [SP("Submitted"), None, None, None, OUT(f"={_lk('Submitted')}", "date")],
         [SP("Target (working days)"), None, None, None, OUT(f"={_lk('TargetDays')}", "int")],
         [SP("Due =WORKDAY(submitted, target, holidays)", text=False), None, None, None,
          OUT('=IF(@F2="Yes",WORKDAY(@F3,@F4,{2:Date:}),WORKDAY(@F3,@F4))', "date", ans=_due_y)],
         [SP("Completed"), None, None, None, OUT(f"={_lk('Completed')}", "date")],
         [SP("Verdict"), None, None, None, OUT('=IF(@F6<=@F5,"✔ on time","✘ late by "&(NETWORKDAYS(@F5,@F6)-1)&" working days")', span=3,
                                                   ans="✔ on time" if _D(_x53.Completed) <= _due_y else "✘")],
         [None],
         [H("Mon"), H("Tue"), H("Wed"), H("Thu"), H("Fri"), H("Sat"), H("Sun")]]
_s0 = len(_g253) + 1
for w in range(6):
    _g253.append([OUT(f"=@$F$3-MOD(@$F$3-2,7)+{7 * w + j}", "d mmm") for j in range(7)])
_s1 = len(_g253)
_g253 += [[None], [C("Blue = submitted · green = due · red = public holiday · yellow = completed", span=7)]]
I["2.8.53"] = [LV("Due-date planner with a six-week calendar", _g253, [
    ("Read @F3:@F7 and find the coloured days in the calendar",
     f"Submitted Fri 21 Mar, 21 working days, due {_due_y:%a %d %b}: WORKDAY skips weekends, Good Friday and Easter Monday. Completed {_D(_x53.Completed):%d %b}: ✔"),
    ("Change @F2 to No", f"Due {_due_n:%a %d %b}: two days earlier, landing on Easter Monday itself"),
    ("Back to Yes. Pick APP-8122 in @F1", f"Due {_wd(_x22.Submitted, _x22.TargetDays, _hd):%d %b} (Workers' Day also skipped); completed {_D(_x22.Completed):%d %b}, well inside"),
    ("Pick APP-8125 (a C of O, 60 days)", f"Due {_wd(_x25.Submitted, _x25.TargetDays, _hd):%d %b}, completed {_D(_x25.Completed):%d %b}: ✘ late. The calendar shows only the first six weeks"),
], reset="Reset: APP-8114 in @F1; Yes in @F2", dv=[("@F1", {"validate": "list", "source": "={1:AppID:}"}), ("@F2", ["Yes", "No"])],
    cf=[(f"@B{_s0}:@H{_s1}", f"=@B{_s0}=@$F$5", "good"), (f"@B{_s0}:@H{_s1}", f"=@B{_s0}=@$F$3", "blue"),
        (f"@B{_s0}:@H{_s1}", f"=COUNTIF({_abs('Date', 2)},@B{_s0})>0", "bad"), (f"@B{_s0}:@H{_s1}", f"=@B{_s0}=@$F$6", "pick"),
        ("@F7", '=LEFT(@F7,1)="✔"', "good"), ("@F7", '=LEFT(@F7,1)="✘"', "bad")])]
assert _due_y == _dt2.date(2025, 4, 23) and _due_n == _dt2.date(2025, 4, 21)

d, _pl = B("2.8.54", 1), B("2.8.54", 2)
_t54 = "{2:ProductID}{2:1}:{2:UnitCost}{2:n}"
_mt = ["FALSE (exact)", "TRUE (approximate)"]
_g254 = [[SP("ProductID"), None, None, None, IN("P05", text=True)],
         [SP("Column number"), None, None, None, IN(4, "int")],
         [SP("Match type"), None, None, None, IN("FALSE (exact)", span=2)],
         [SP("Column it returns"), None, None, None, OUT('=IFERROR(INDEX({2:ProductID}{2:h}:{2:UnitCost}{2:h},@F2),"(none: only 5 columns)")', span=2)],
         [SP("=VLOOKUP(id, product list, col, type)", text=True), None, None, None,
          OUT(f'=IFERROR(VLOOKUP(@F1,{_t54},@F2,LEFT(@F3,4)="TRUE"),IF(@F2>5,"✘ #REF!: the list has 5 columns","✘ #N/A: not in the list"))', "#,##0", span=3)],
         [None],
         [H("OrderID"), H("Product", span=2), None, H("Qty"), H("UnitPrice"), H("Line total", span=2)]]
_a54 = len(_g254) + 1
_price = dict(zip(_pl.ProductID, _pl.UnitPrice))
for k in range(1, len(d) + 1):
    r = len(_g254) + 1
    p = f"INDEX({{1:ProductID:}},{k})"
    _g254.append([OUT(f"=INDEX({{1:OrderID:}},{k})"), OUT(f"=VLOOKUP({p},{_t54},2,FALSE)", span=2), None, OUT(f"=INDEX({{1:Qty:}},{k})", "int"),
                  OUT(f"=VLOOKUP({p},{_t54},4,FALSE)", "naira"), OUT(f"=@E{r}*@F{r}", "naira", span=2)])
_b54 = len(_g254)
_rev = int(sum(_price[p] * q for p, q in zip(d.ProductID, d.Qty)))
_p03 = int(d.Qty[d.ProductID == "P03"].sum())
_g254 += [[None], [SP("Revenue"), None, None, None, None, OUT(f"=SUM(@G{_a54}:@G{_b54})", "naira", span=2)]]
I["2.8.54"] = [LV("VLOOKUP explorer, and a price list that feeds the orders", _g254, [
    ("Read @F5", f"P05 → ₦{_price['P05']:,}: column 4 of the product list is UnitPrice"),
    ("Change @F2 to 2, then 6", "2 gives Rice 50kg; 6 gives #REF!: the column number cannot pass the table's right edge"),
    ("Set @F2 back to 4. Type P5 in @F1, then P13", "Both #N/A: P5 is not P05, and P13 does not exist"),
    ("With P13 still in @F1, change @F3 to TRUE (approximate)", f"₦{_price['P12']:,}, the price of P12: approximate match quietly returns the nearest smaller ID. Always use FALSE for codes"),
    ("Change the UnitPrice of P03 in the product list above (cell {2:UnitPrice@3}) from 38000 to 40000",
     f"Every P03 line reprices; revenue rises by ₦{2000 * _p03:,} ({_p03} units). One price list, no retyping"),
], reset="Reset: P05 in @F1; 4 in @F2; FALSE (exact) in @F3; 38000 in {2:UnitPrice@3}",
    dv=[("@F1", {"validate": "list", "source": "={2:ProductID:}", "error_type": "information"}),
        ("@F2", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": 6}), ("@F3", _mt)],
    cf=[("@F5", '=LEFT(@F5,1)="✘"', "bad")])]

d = B("2.8.55")
_hd55 = list(d.columns)
_mm = ["0 exact", "-1 exact or next smaller", "1 exact or next larger"]
_t55, _h55 = "{StaffID}{1}:{MonthlySalary}{n}", "{StaffID}{h}:{MonthlySalary}{h}"
_col = lambda c: f"INDEX({_t55},0,MATCH({c},{_h55},0))"
I["2.8.55"] = [LV("XLOOKUP: any direction, its own 'not found', nearest match", [
    [SP("Find"), None, None, None, IN("EMP-305", text=True, span=2)],
    [SP("Search in"), None, None, None, IN("StaffID", span=2)],
    [SP("Return"), None, None, None, IN("MonthlySalary", span=2)],
    [SP("If not found, show"), None, None, None, IN("not found", span=2)],
    [SP("Match mode"), None, None, None, IN("0 exact", span=3)],
    [None],
    [SP("Result"), None, None, None, OUT(f"=XLOOKUP(@F1,{_col('@F2')},{_col('@F3')},@F4,VALUE(LEFT(@F5,2)))", "#,##0", span=3, dyn=True,
                                         ans=int(d.MonthlySalary[d.StaffID == "EMP-305"].iloc[0]))],
    [SP("The formula"), None, None, None, OUT('="=XLOOKUP("""&@F1&""", "&@F2&", "&@F3&", """&@F4&""", "&VALUE(LEFT(@F5,2))&")"', span=4)],
    [SP("Could VLOOKUP do it?"), None, None, None,
     OUT(f'=IF(MATCH(@F3,{_h55},0)<MATCH(@F2,{_h55},0),"✘ no: the answer is LEFT of the search column","✔ yes, with a column number")', span=4)],
], [
    ("Read @F7", "₦298,000: Bolaji Agu's salary"),
    ("Set @F2 to Name, @F3 to StaffID, @F1 to Oluwaseun Yusuf", "EMP-308: XLOOKUP looks left. @F9 says VLOOKUP cannot"),
    ("Type EMP-999 in @F1 with @F2 back on StaffID", "not found: the fourth argument replaces IFERROR. Change @F4 to Check the ID"),
    ("Set @F2 to MonthlySalary, @F3 to Name, @F1 to 500000", "not found: nobody earns exactly ₦500,000"),
    ("Change @F5 to -1, then 1", "Mfon Bassey (₦489,000) and Vivian Sani (₦511,000): nearest below and above, and the list is NOT sorted"),
], reset="Reset: EMP-305, StaffID, MonthlySalary, not found, 0 exact in @F1:@F5",
    dv=[("@F2", _hd55), ("@F3", _hd55), ("@F5", _mm)], cf=[("@F9", '=LEFT(@F9,1)="✘"', "bad"), ("@F9", '=LEFT(@F9,1)="✔"', "good")])]
_s55 = d.set_index("Name").MonthlySalary
assert d.Name[d.StaffID == "EMP-308"].iloc[0] == "Oluwaseun Yusuf" and _s55[_s55 <= 500000].idxmax() == "Mfon Bassey" and _s55[_s55 >= 500000].idxmin() == "Vivian Sani"

d = B("2.8.56")
_t56, _h56 = "{Campaign}{1}:{Sales}{n}", "{Campaign}{h}:{Sales}{h}"
_cross = f"${{Campaign}}${{1}}:${{Sales}}${{n}}"
_r0f = f"MIN(ROW({_cross}))"; _c0f = f"MIN(COLUMN({_cross}))"
I["2.8.56"] = [LV("INDEX as coordinates: watch the crosshair in the table above", [
    [SP("Row (0–8)"), None, None, None, IN(5, "int")],
    [SP("Column (0–7)"), None, None, None, IN(6, "int")],
    [None],
    [SP("Campaign in that row"), None, None, None, OUT('=IF(@F1=0,"(every row)",INDEX({Campaign:},@F1))', span=2)],
    [SP("Header of that column"), None, None, None, OUT(f'=IF(@F2=0,"(every column)",INDEX({_h56},@F2))', span=2)],
    [SP("=INDEX(table, row, col)", text=True), None, None, None,
     OUT(f'=IF(@F1*@F2>0,INDEX({_t56},@F1,@F2),IF(@F2=0,"a whole row: type it in an empty cell to see it spill",IF(@F2<3,"a whole text column","SUM of the column: "&TEXT(SUM(INDEX({_t56},0,@F2)),"#,##0"))))',
         "#,##0", span=4, wrap=True)],
    [SP("The formula"), None, None, None, OUT('="=INDEX(table, "&@F1&", "&@F2&")"', span=3)],
], [
    ("Read @F6, then look at the data table above", f"{int(d.Leads[4]):,}: row 5 is Google Search, column 6 is Leads. The green cell is the answer; the blue cross is its row and column"),
    ("Change @F1 to 3 and @F2 to 5", "0 clicks for Billboard Ikeja: INDEX does not search, it just goes to an address"),
    ("Change @F1 to 0 (keep column 5, then try 7)", f"Row 0 means the whole column: {int(d.Clicks.sum()):,} clicks, then ₦{int(d.Sales.sum()):,} sales"),
    ("Ask: how would you find the row for TV Spot NTA without counting?", "MATCH: the next topic. INDEX + MATCH together replace VLOOKUP"),
], reset="Reset: 5 in @F1; 6 in @F2",
    dv=[("@F1", {"validate": "integer", "criteria": "between", "minimum": 0, "maximum": len(d)}),
        ("@F2", {"validate": "integer", "criteria": "between", "minimum": 0, "maximum": 7})],
    cf=[("{Campaign}{1}:{Sales}{n}", f"=AND(ROW()-{_r0f}+1=@$F$1,COLUMN()-{_c0f}+1=@$F$2)", "good"),
        ("{Campaign}{1}:{Sales}{n}", f"=OR(AND(@$F$1>0,ROW()-{_r0f}+1=@$F$1),AND(@$F$2>0,COLUMN()-{_c0f}+1=@$F$2))", "blue")])]

d = B("2.8.57")
_bands = [(0, "Small"), (1200, "Medium"), (1500, "Large"), (1800, "Flagship")]
_band = lambda v, th=_bands: [n for t, n in th if v >= t][-1]
_g257 = [[SP("Find a store (wildcards * ? allowed)"), None, None, None, IN("Garki", span=2)],
         [SP("=MATCH(store, Store, 0)", text=True), None, None, None, OUT('=IFERROR(MATCH(@F1,{Store:},0),"✘ not in the list")', span=2)],
         [SP("…then INDEX: city · zone · sqm"), None, None, None, OUT('=IFERROR(INDEX({City:},@F2),"")'), OUT('=IFERROR(INDEX({Zone:},@F2),"")', span=2), None,
          OUT('=IFERROR(INDEX({FloorSqm:},@F2),"")', "#,##0")],
         [None],
         [H("From sqm (ascending)", span=2), None, H("Band", span=2), None, H("Store"), H("Sqm"), H("Band row"), H("Band")]]
_a57 = len(_g257) + 1
for j in range(max(len(_bands), len(d))):
    r = len(_g257) + 1
    row = [IN(_bands[j][0], "#,##0", span=2), None, IN(_bands[j][1], span=2), None] if j < len(_bands) else [None, None, None, None]
    if j < len(d):
        row += [OUT(f"=INDEX({{Store:}},{j + 1})"), OUT(f"=INDEX({{FloorSqm:}},{j + 1})", "#,##0"),
                OUT(f'=IFERROR(MATCH(@G{r},@$B${_a57}:@$B${_a57 + len(_bands) - 1},1),"✘")', "int"),
                OUT(f'=IFERROR(INDEX(@$D${_a57}:@$D${_a57 + len(_bands) - 1},@H{r}),"✘ no band")')]
    _g257.append(row)
_b57 = _a57 + len(d) - 1
_bands2 = [(0, "Small"), (1250, "Medium"), (1500, "Large"), (1800, "Flagship")]
I["2.8.57"] = [LV("MATCH finds the position; type 1 puts numbers into bands", _g257, [
    ("Read @F2:@I3", f"Garki is store 5: Abuja, North-Central, {int(d.FloorSqm[4]):,} sqm"),
    ("Type gar* in @F1, then GARKI, then *gari", "5, 5 and 8: MATCH 0 accepts wildcards and ignores case"),
    ("Read the Band column", f"MATCH(sqm, thresholds, 1) finds the last threshold ≤ the size: {sum(_band(v) == 'Medium' for v in d.FloorSqm)} Medium, {sum(_band(v) == 'Large' for v in d.FloorSqm)} Large"),
    (f"Change @B{_a57 + 1} from 1200 to 1250", f"Bodija (1,200 sqm) drops to {_band(1200, _bands2)}: change the rule in one cell, every store re-bands"),
    (f"Now type 1600 in @B{_a57}", "The thresholds are no longer ascending: bands go wrong or show ✘. Type 1 needs a sorted list"),
], reset=f"Reset: Garki in @F1; 0, 1200, 1500, 1800 in @B{_a57}:@B{_a57 + 3}",
    cf=[(f"@I{_a57}:@I{_b57}", f'=LEFT(@I{_a57},1)="✘"', "bad"), (f"@I{_a57}:@I{_b57}", f'=@I{_a57}="Flagship"', "good")])]

d = B("2.8.58")
_br = ["(any)"] + sorted(d.Branch.unique()); _st = ["(any)", "Current", "Late", "Default"]
_cols58 = ["LoanID", "Branch", "Sector", "LoanAmount", "Status"]
_t58 = "{LoanID}{1}:{Status}{n}"
_cnd = '((({Branch:}=@$F$1)+(@$F$1="(any)"))>0)*((({Status:}=@$F$2)+(@$F$2="(any)"))>0)*({LoanAmount:}>@$F$3)'
_sel = d[(d.Branch == "Ikeja") & (d.LoanAmount > 5000000)]
_g258 = [[SP("Branch"), None, None, None, IN("Ikeja", span=2)],
         [SP("Status"), None, None, None, IN("(any)", span=2)],
         [SP("Loan amount above"), None, None, None, IN(5000000, "naira", span=2)],
         [None],
         [SP("Loans that match"), None, None, None, OUT(f"=SUMPRODUCT({_cnd})", "int")],
         [SP("Their total"), None, None, None, OUT(f"=SUMPRODUCT({_cnd}*{{LoanAmount:}})", "naira", span=2)],
         [SP("Type this in an empty cell to the right to see the real spill"), None, None, None,
          C("=FILTER({LoanID}{1}:{Status}{n}, ({Branch:}=\"Ikeja\")*({LoanAmount:}>5000000))", span=4, wrap=True, tok=True)],
         [None],
         [H("LoanID"), H("Branch"), H("Sector", span=2), None, H("LoanAmount", span=2), None, H("Status")]]
_shown = 8
for k in range(1, _shown + 1):
    row = []
    for j, (cn, sp, fm) in enumerate([("LoanID", 1, "gen"), ("Branch", 1, "gen"), ("Sector", 2, "gen"), ("LoanAmount", 2, "naira"), ("Status", 1, "gen")], 1):
        v = _sel.iloc[k - 1][cn] if k <= len(_sel) else ""
        v = int(v) if cn == "LoanAmount" and v != "" else v
        f = f'=IFERROR(INDEX(FILTER({_t58},{_cnd},""),{k},{j}),"")'
        if k == 1 and j == 1:
            f = f'=IF(@F5=0,"No loans match",INDEX(FILTER({_t58},{_cnd},""),1,1))'
        row.append(OUT(f, fm, dyn=True, ans=v, **({"span": sp} if sp > 1 else {})))
        row += [None] * (sp - 1)
    _g258.append(row)
_g258 += [[C(f"The grid shows the first {_shown} matches; the typed FILTER shows them all", span=7)]]
_dfl = d[d.Status == "Default"]
_ik = d[(d.Branch == "Ikeja") & (d.Status == "Default")]
_big = d[d.LoanAmount > 5000000]
I["2.8.58"] = [LV("Filter panel: three conditions, one live list", _g258, [
    ("Read @F5:@F6 and the list", f"{len(_sel)} Ikeja loans above ₦5m, ₦{int(_sel.LoanAmount.sum()):,} in total"),
    ("Change @F1 to (any), @F2 to Default, @F3 to 0", f"All {len(_dfl)} defaulted loans: the slide's first FILTER"),
    ("Change @F1 back to Ikeja", f"{len(_ik)} of them " + ("is" if len(_ik) == 1 else "are") + " in Ikeja: conditions multiply (AND)"),
    ("Set @F1 and @F2 to (any) and @F3 to 5000000", f"{len(_big)} loans above ₦5m: more than the grid shows. Type the formula from @F7 in column K to see every row spill"),
], reset="Reset: Ikeja, (any), 5000000 in @F1:@F3", dv=[("@F1", _br), ("@F2", _st)])]

d = B("2.8.59")
_c59 = ["Store", "Category", "Payment"]
_t59, _h59 = "{OrderID}{1}:{Payment}{n}", "{OrderID}{h}:{Payment}{h}"
_cc = f"INDEX({_t59},0,MATCH(@$F$1,{_h59},0))"
_u59 = list(dict.fromkeys(d.Payment))
_cnt59 = d.Payment.value_counts()
_g259 = [[SP("Column"), None, None, None, IN("Payment", span=2)],
         [SP("Only values that appear once?"), None, None, None, IN("No")],
         [SP("Distinct values =ROWS(UNIQUE(col))", text=False), None, None, None,
          OUT(f'=IFERROR(ROWS(UNIQUE({_cc},FALSE,@F2="Yes")),0)', "int", dyn=True, ans=len(_u59))],
         [None],
         [H("Value", span=2), None, H("Orders"), H("Share"), H("Bar", span=3)]]
_a59 = len(_g259) + 1
for k in range(1, 9):
    r = len(_g259) + 1
    v = _u59[k - 1] if k <= len(_u59) else ""
    n = int(_cnt59[v]) if v else ""
    _g259.append([OUT(f'=IFERROR(INDEX(UNIQUE({_cc},FALSE,@$F$2="Yes"),{k}),"")', span=2, dyn=True, ans=v), None,
                  OUT(f'=IF(@B{r}="","",COUNTIF({_cc},@B{r}))', "int", ans=n),
                  OUT(f'=IF(@B{r}="","",@D{r}/{len(d)})', "pct0", ans=(n / len(d)) if v else ""),
                  OUT(f'=IF(@B{r}="","",REPT("█",@D{r}))', "bar", span=3, ans=("█" * n) if v else "")])
_b59 = len(_g259)
_st59 = d.Store.value_counts()
I["2.8.59"] = [LV("UNIQUE + COUNTIF: a live mini-pivot", _g259, [
    ("Read the table", f"{len(_u59)} payment methods in order of first appearance; Transfer leads with {_cnt59['Transfer']} of {len(d)}"),
    ("Change @F1 to Store", f"{d.Store.nunique()} stores; {_st59.idxmax()} has {_st59.max()} orders"),
    ("Change @F2 to Yes", f"Only {', '.join(_st59[_st59 == 1].index)}: UNIQUE's third argument keeps values that appear exactly once"),
    ("Change @F1 to Category with @F2 still Yes", "Empty, count 0: every category repeats"),
    ("Ask: why not a pivot table?", "This updates the moment data changes, with no Refresh. A pivot is better for big, many-field summaries"),
], reset="Reset: Payment in @F1; No in @F2", dv=[("@F1", _c59), ("@F2", ["No", "Yes"])])]
assert list(_st59[_st59 == 1].index) == ["Sabon Gari"] and (d.Category.value_counts() > 1).all()

d = B("2.8.60")
_c60 = list(d.columns)
_t60, _h60 = "{FarmID}{1}:{YieldTonnes}{n}", "{FarmID}{h}:{YieldTonnes}{h}"
_rows60 = sorted(d.itertuples(index=False), key=lambda x: _xk(x.YieldTonnes), reverse=True)
_g260 = [[SP("Sort by"), None, None, None, IN("YieldTonnes", span=2)],
         [SP("Order"), None, None, None, IN("Descending", span=2)],
         [SP("Show the top"), None, None, None, IN(10, "int")],
         [None],
         [H("#"), H("FarmID"), H("Crop", span=2), None, H("YieldTonnes")]]
_a60 = len(_g260) + 1
for k in range(1, len(d) + 1):
    x = _rows60[k - 1]
    srt = f'SORT({_t60},MATCH(@$F$1,{_h60},0),IF(@$F$2="Ascending",1,-1))'
    _g260.append([OUT(f'=IF({k}>@$F$3,"",{k})', "int", ans=k),
                  OUT(f'=IF({k}>@$F$3,"",INDEX({srt},{k},1))', dyn=True, ans=x.FarmID),
                  OUT(f'=IF({k}>@$F$3,"",INDEX({srt},{k},2))', dyn=True, ans=x.Crop, span=2), None,
                  OUT(f'=IF({k}>@$F$3,"",INDEX({srt},{k},3))', "dec1", dyn=True, ans=float(x.YieldTonnes))])
_b60 = len(_g260)
_mz = [x.FarmID for x in d.itertuples() if x.Crop == "Maize"]
I["2.8.60"] = [LV("SORT control panel", _g260, [
    ("Read the list", f"{_rows60[0].FarmID} ({_rows60[0].Crop}) leads with {_rows60[0].YieldTonnes} t. Ask: is cassava tonnage comparable with rice?"),
    ("Change @F3 to 3", f"Top 3: {', '.join(f'{x.FarmID} {x.YieldTonnes}' for x in _rows60[:3])}"),
    ("Back to 10. Set @F1 to Crop and @F2 to Ascending", f"Cassava, then Maize ({', '.join(_mz)}), then Rice: ties keep their original order"),
    ("Point at the data table above", "Unchanged. SORT returns a sorted copy; Data > Sort rearranges the original"),
], reset="Reset: YieldTonnes, Descending, 10 in @F1:@F3",
    dv=[("@F1", _c60), ("@F2", ["Descending", "Ascending"]), ("@F3", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": len(d)})],
    cf=[(f"@B{_a60}:@F{_b60}", f'=AND(@B{_a60}<>"",@B{_a60}<=3)', "good")])]

d = B("2.8.61")
_c61 = list(d.columns)
_t61, _h61 = "{Name}{1}:{MonthlySalary}{n}", "{Name}{h}:{MonthlySalary}{h}"
_key = lambda c: f"INDEX({_t61},0,MATCH({c},{_h61},0))"
_o = lambda c: f'IF({c}="Ascending",1,-1)'
_k2 = _key('IF(@$F$3="(none)",@$F$1,@$F$3)')
_by = f'SORTBY({_t61},{_key("@$F$1")},{_o("@$F$2")},{_k2},{_o("@$F$4")})'
_r61 = sorted(d.itertuples(index=False), key=lambda x: x.MonthlySalary, reverse=True)
_g261 = [[SP("Sort by"), None, None, None, IN("MonthlySalary", span=2)],
         [SP("Order"), None, None, None, IN("Descending", span=2)],
         [SP("Then by"), None, None, None, IN("(none)", span=2)],
         [SP("Then order"), None, None, None, IN("Descending", span=2)],
         [SP("Show the salary column?"), None, None, None, IN("No")],
         [None],
         [H("Name", span=2), None, H("Dept", span=2), None, H("MonthlySalary")]]
_a61 = len(_g261) + 1
for k in range(1, len(d) + 1):
    x = _r61[k - 1]
    _g261.append([OUT(f"=INDEX({_by},{k},1)", span=2, dyn=True, ans=x.Name), None, OUT(f"=INDEX({_by},{k},2)", span=2, dyn=True, ans=x.Dept), None,
                  OUT(f'=IF(@$F$5="Yes",INDEX({_by},{k},3),"•••")', "naira", dyn=True, ans="•••")])
_b61 = len(_g261)
_two = sorted(sorted(d.itertuples(index=False), key=lambda x: x.MonthlySalary, reverse=True), key=lambda x: x.Dept.lower())
_it = [x.Name for x in _two if x.Dept == "IT"]
I["2.8.61"] = [LV("SORTBY: sort by a column you do not show, and by two levels", _g261, [
    ("Read the list", f"{_r61[0].Name} first, {_r61[-1].Name} last: ranked by pay with the pay hidden. SORT cannot do that, SORTBY can"),
    ("Change @F5 to Yes", "The salaries appear and confirm the order"),
    ("Set @F1 to Dept, @F2 to Ascending, @F3 to MonthlySalary, @F4 to Descending",
     f"Finance, HR, IT, Operations, Sales; inside IT: {', '.join(_it)}, highest first"),
    ("Change @F4 to Ascending", f"Inside IT the order flips: {_it[-1]} first"),
], reset="Reset: MonthlySalary, Descending, (none), Descending, No in @F1:@F5",
    dv=[("@F1", _c61), ("@F2", ["Descending", "Ascending"]), ("@F3", ["(none)"] + _c61), ("@F4", ["Descending", "Ascending"]), ("@F5", ["No", "Yes"])])]


# ---------------------------------------------------------------- 2.9 The M language
_x = lambda s: '"' + str(s).replace('"', '""') + '"'           # Excel string literal
_arr = lambda xs: "{" + ",".join(_x(v) for v in xs) + "}"
_LET = ['let', '    Source = Excel.CurrentWorkbook(){[Name="tM"]}[Content],',
        '    Typed = Table.TransformColumnTypes(Source, {{"LOS", Int64.Type}, {"Bill", Int64.Type}}),',
        '    Long = Table.SelectRows(Typed, each [LOS] > 7)', 'in', '    Long']

_clk = [("Remove Columns (Notes)", "Table.RemoveColumns", 'Table.RemoveColumns(Source, {"Notes"})'),
        ("Filter LOS: greater than 7", "Table.SelectRows", 'Table.SelectRows(Typed, each [LOS] > 7)'),
        ("Data Type: Whole Number", "Table.TransformColumnTypes", 'Table.TransformColumnTypes(Source, {{"LOS", Int64.Type}})'),
        ("Format > Trim (Ward)", "Table.TransformColumns", 'Table.TransformColumns(Typed, {{"Ward", Text.Trim, type text}})'),
        ("Sort Descending (LOS)", "Table.Sort", 'Table.Sort(Long, {{"LOS", Order.Descending}})'),
        ("Group By Ward (count rows)", "Table.Group", 'Table.Group(Long, {"Ward"}, {{"Patients", each Table.RowCount(_), Int64.Type}})')]
_g291 = [[H("You click…", span=3), None, None, H("Class guess: the M function", span=3), None, None, H("✔ / ✘")]]
_c291 = []
for c, f, m in _clk:
    r = len(_g291) + 1
    _c291.append(r)
    _g291.append([C(c, span=3), None, None, IN(None, span=3), None, None, OUT(f'=IF(@E{r}="","",IF(@E{r}="{f}","✔","✘"))', ans="")])
    _g291.append([C("   M it writes:"), OUT(f'=IF(@E{r}="","?",{_x(m)})', span=6, ans="?")])
_g291 += [[None], [SP("Score"), None, None, None, OUT("=" + "+".join(f'(@H{r}="✔")' for r in _c291) + f'&" / {len(_clk)}"', ans=f"0 / {len(_clk)}")]]
I["2.9.1"] = [LV("Match the click to the M it writes", _g291, [
    ("The class matches each click to a function. Pick their answer in each yellow cell", "✔ / ✘, and the real line of M appears underneath"),
    ("Read the revealed lines", "Family.Action names: the click Sort writes Table.Sort, the click Group By writes Table.Group"),
    ("Point at the first argument of each line (Source, Typed, Long)", "Every step names the step it builds on: that is the chain in 2.9.5"),
    ("Point at the Trim line", "A Text function (Text.Trim) inside a Table function: Power Query applies it to every row of Ward"),
], reset=f"Reset: delete the guesses in {', '.join('@E' + str(r) for r in _c291)}", dv=[(f"@E{r}", sorted(f for _, f, _ in _clk)) for r in _c291],
    cf=[(f"@H2:@H{_c291[-1]}", '=@H2="✔"', "good"), (f"@H2:@H{_c291[-1]}", '=@H2="✘"', "bad")], ok_empty=[f"E{r}" for r in _c291])]

_mf = ["Text.Upper", "Text.Lower", "Text.Proper", "Text.Trim", "Table.SelectRows", "Table.Group", "List.Sum", "Date.Year"]
_cities = ["Lagos", "lagos", "LAGOS", "Lagos", "Abuja", "abuja"]
_g292 = [[SP("Type an M function name"), None, None, None, IN("text.upper", text=True, span=2)],
         [SP("Power Query says"), None, None, None,
          OUT(f'=IF(SUMPRODUCT(--EXACT(@F1,{_arr(_mf)}))>0,"✔ valid: "&@F1,IF(ISNUMBER(MATCH(@F1,{_arr(_mf)},0)),"✘ Expression.Error: The name \'"&@F1&"\' wasn\'t recognized. Did you mean "&INDEX({_arr(_mf)},MATCH(@F1,{_arr(_mf)},0))&"?","✘ not one of the functions in this demo"))',
              span=4, wrap=True, ans="✘ Expression.Error: The name 'text.upper' wasn't recognized. Did you mean Text.Upper?")],
         [None],
         [SP("Value A"), None, None, None, IN("Lagos", text=True)],
         [SP("Value B"), None, None, None, IN("lagos", text=True)],
         [SP("Excel: =A=B", text=True), None, None, None, OUT("=@F4=@F5")],
         [SP("M: A = B"), None, None, None, OUT('=IF(EXACT(@F4,@F5),"true","false")', ans="false")],
         [None],
         [H("City as typed", span=2), None, H("Excel counts"), H("M counts"), H("After Text.Proper", span=2)]]
_a292 = len(_g292) + 1
for j, cty in enumerate(_cities):
    r = len(_g292) + 1
    _g292.append([IN(cty, text=True, span=2), None, OUT(f"=COUNTIF(@$B${_a292}:@$B${_a292 + 5},@B{r})", "int"),
                  OUT(f"=SUMPRODUCT(--EXACT(@$B${_a292}:@$B${_a292 + 5},@B{r}))", "int", ans=_cities.count(cty)), OUT(f"=PROPER(@B{r})", span=2)])
_b292 = len(_g292)
_rg = f"@$B${_a292}:@$B${_b292}"
_g292 += [[None],
          [SP("Groups: Excel pivot / COUNTIF"), None, None, None, OUT(f"=SUMPRODUCT(1/COUNTIF({_rg},{_rg}))", "int", dyn=True, ans=len({c.lower() for c in _cities}))],
          [SP("Groups: Power Query Group By"), None, None, None,
           OUT(f"=SUMPRODUCT(1/MMULT(--EXACT({_rg},TRANSPOSE({_rg})),ROW({_rg})^0))", "int", dyn=True, ans=len(set(_cities)))],
          [SP("Groups after Text.Proper"), None, None, None,
           OUT(f"=SUMPRODUCT(1/MMULT(--EXACT(PROPER({_rg}),TRANSPOSE(PROPER({_rg}))),ROW({_rg})^0))", "int", dyn=True, ans=len({c.title() for c in _cities}))]]
I["2.9.2"] = [LV("Case-sensitivity tester", _g292, [
    ("Read @F2", "text.upper is an error in M; Power Query even suggests Text.Upper"),
    ("Type Text.Upper in @F1, then TEXT.UPPER", "✔ valid, then ✘: only the exact case works"),
    ("Read @F6:@F7", "Excel says TRUE; M says false. 'Lagos' and 'lagos' are different values in M"),
    ("Read the city counts and the three group totals",
     f"Excel sees {sum(c.lower() == 'lagos' for c in _cities)} Lagos and {len({c.lower() for c in _cities})} groups; Group By in Power Query makes {len(set(_cities))} groups"),
    ("Point at 'Groups after Text.Proper'", "Standardise case first (Transform > Format), then group or merge"),
], reset=f"Reset: text.upper in @F1; Lagos and lagos in @F4:@F5; the six cities in @B{_a292}:@B{_b292}",
    cf=[("@F2", '=LEFT(@F2,1)="✔"', "good"), ("@F2", '=LEFT(@F2,1)="✘"', "bad")])]

_vers = ["Version A", "Version B", "Version C", "Version D", "Version E", "Version F"]
_bug = {"Version A": (2, "a missing comma at the end: M reads Source and Typed as one step", {2: _LET[1][:-1]}),
        "Version B": (4, "a comma after the last step: it promises another step, but 'in' comes next", {4: _LET[3] + ","}),
        "Version C": (4, "Expression.Error: The name 'table.SelectRows' wasn't recognized", {4: _LET[3].replace("Table.", "table.")}),
        "Version D": (6, "Expression.Error: The name 'Filtered' wasn't recognized: 'in' must name a step that exists", {6: "    Filtered"}),
        "Version E": (3, "Expression.Error: The name 'source' wasn't recognized: step names are case-sensitive too", {3: _LET[2].replace("(Source", "(source")}),
        "Version F": (0, "nothing: this is the correct query", {})}
_g293 = [[SP("Version"), None, None, None, IN("Version A", span=2)],
         [SP("Class vote: which line is broken? (0 = none)"), None, None, None, IN(None, "int")],
         [SP("Verdict"), None, None, None,
          OUT('=IF(@F2="","?",IF(@F2=' + f"CHOOSE(MATCH(@F1,{_arr(_vers)},0)," + ",".join(str(_bug[v][0]) for v in _vers) + '),"✔ line "&@F2&": "&'
              + f"CHOOSE(MATCH(@F1,{_arr(_vers)},0)," + ",".join(_x(_bug[v][1]) for v in _vers) + '),"✘ not line "&@F2&": look again"))', span=4, wrap=True, ans="?")],
         [None],
         [H("Line"), H("Code", span=7)]]
_a293 = len(_g293) + 1
for i, ln in enumerate(_LET, 1):
    alts = [_bug[v][2].get(i, ln) for v in _vers]
    _g293.append([C(i), OUT(f"=CHOOSE(MATCH(@$F$1,{_arr(_vers)},0)," + ",".join(_x(a) for a in alts) + ")", span=7, ans=alts[0])])
_b293 = len(_g293)
_wl = f"CHOOSE(MATCH(@$F$1,{_arr(_vers)},0)," + ",".join(str(_bug[v][0]) for v in _vers) + ")"
I["2.9.3"] = [LV("Find the bug: six versions of the same query", _g293, [
    ("Version A. Compare with the correct code above; the class votes a line number into @F2", "Line 2: the comma is missing. ✔ lights the broken line"),
    ("Pick Version B, clear @F2, vote again", "Line 4: a comma after the last step"),
    ("Versions C, D and E", "C: table.SelectRows (case). D: in names a step that does not exist. E: source is not Source"),
    ("Version F", "Vote 0: nothing is broken. The class has now seen every common M syntax error"),
], reset="Reset: Version A in @F1; delete @F2",
    dv=[("@F1", _vers), ("@F2", {"validate": "integer", "criteria": "between", "minimum": 0, "maximum": len(_LET)})],
    cf=[(f"@C{_a293}:@C{_b293}", f'=AND(LEFT(@$F$3,1)="✔",@$B{_a293}={_wl})', "good"),
        ("@F3", '=LEFT(@F3,1)="✔"', "good"), ("@F3", '=LEFT(@F3,1)="✘"', "bad")], ok_empty=["F2"])]

_ty = ["text", "Int64.Type (whole number)", "number (decimal)", "date", "logical"]
_smp = [("08031234567", "text", "A phone number is a label: as a number the leading 0 disappears"),
        ("MSH-2001", "text", "Letters and a dash: only text can hold it"),
        ("7", "Int64.Type (whole number)", "Days in hospital: whole numbers you can add"),
        ("235000.50", "number (decimal)", "Money with kobo needs decimals"),
        ("14/03/2025", "date", "As a date, Date.Year and date maths work"),
        ("true", "logical", "true / false values are logical"),
        ("00123", "text", "A code with leading zeros stays text, like a phone number")]
_g294 = [[H("Value in the column", span=2), None, H("Class guess: M type", span=2), None, H("✔ / ✘"), H("Why", span=3)]]
for v, a, why in _smp:
    r = len(_g294) + 1
    _g294.append([C(v, span=2, text=True), None, IN(None, span=2), None, OUT(f'=IF(@D{r}="","",IF(@D{r}={_x(a)},"✔","✘"))', ans=""),
                  OUT(f'=IF(@D{r}="","?",{_x(why)})', span=3, wrap=True, ans="?")])
_n294 = len(_g294)
_g294 += [[None], [SP("Score"), None, None, None, OUT(f'=COUNTIF(@F2:@F{_n294},"✔")&" / {len(_smp)}"', ans=f"0 / {len(_smp)}")],
          [SP("08031234567 loaded as Int64.Type shows"), None, None, None, OUT('=VALUE("08031234567")', "0")]]
I["2.9.4"] = [LV("Type detective: which M type should each column get?", _g294, [
    ("The class picks a type for each value in column D", "✔ / ✘ and the reason appear"),
    ("Discuss any ✘ on the phone or 00123 rows", "Numbers you never add up (phones, codes, IDs) stay text"),
    (f"Point at @F{_n294 + 3}", "8031234567: the leading 0 is gone for good once the column is typed as a number"),
    ("In Power Query, click the type icon (ABC/123) on a column header", "The same five choices; the icon is the quickest way to set the type"),
], reset=f"Reset: delete @D2:@D{_n294}", dv=[(f"@D2:@D{_n294}", _ty)],
    cf=[(f"@F2:@F{_n294}", '=@F2="✔"', "good"), (f"@F2:@F{_n294}", '=@F2="✘"', "bad")])]

d = B("2.9.5")
_ops = [">", ">=", "<", "<=", "="]
_opf = {">": lambda a, b: a > b, ">=": lambda a, b: a >= b, "<": lambda a, b: a < b, "<=": lambda a, b: a <= b, "=": lambda a, b: a == b}
_k95 = lambda op, v: int(sum(_opf[op](x, v) for x in d.LOS))
_keep = f"CHOOSE(MATCH(@F1,{_arr(_ops)},0),{{LOS:}}>@F2,{{LOS:}}>=@F2,{{LOS:}}<@F2,{{LOS:}}<=@F2,{{LOS:}}=@F2)"
_g295 = [[SP("Operator"), None, None, None, IN(">", text=True)],
         [SP("LOS value"), None, None, None, IN(7, "int")],
         [SP("Class prediction: rows kept"), None, None, None, IN(None, "int")],
         [None],
         [SP("Rows kept (Excel check)"), None, None, None, OUT('=IF(@F3="","?",COUNTIF({LOS:},@F1&@F2))', "int", ans="?")],
         [SP("Prediction"), None, None, None, OUT('=IF(@F3="","",IF(@F3=@F5,"✔ right","✘ off by "&ABS(@F3-@F5)))', ans="")],
         [SP("Patients kept"), None, None, None, OUT(f'=IF(@F3="","?",TEXTJOIN(", ",TRUE,IF({_keep},{{PatientID:}},"")))', span=4, wrap=True, dyn=True, ans="?")],
         [None],
         [H("M to paste into the Advanced Editor", span=8)]]
_a295 = len(_g295) + 1
for i, ln in enumerate(_LET):
    if i == 3:
        _g295.append([OUT('="    Long = Table.SelectRows(Typed, each [LOS] "&@F1&" "&@F2&")"', span=8)])
    else:
        _g295.append([C(ln, span=8)])
_b295 = len(_g295)
I["2.9.5"] = [LV("Predict, then prove it in Power Query", _g295, [
    ("The class predicts how many admissions have LOS > 7. Type it in @F3", f"{_k95('>', 7)} rows: MSH-2011 and MSH-2014, the fractures"),
    ("Change @F2 to 5, clear @F3 and predict again", f"{_k95('>', 5)} rows. Line 4 of the code changes with it"),
    ("Change @F1 to >= and @F2 to 7", f"{_k95('>=', 7)} rows: the 7-day stays come back in"),
    (f"Data > Get Data > From Other Sources > Blank Query > Home > Advanced Editor. Copy @B{_a295}:@B{_b295}, paste over everything, Done",
     "The same row count as the Excel check: each step used the step before it"),
    ("Close & Load to a new sheet, show it, then delete the sheet and the query", "The workbook is back to normal"),
], reset="Reset: > in @F1; 7 in @F2; delete @F3", dv=[("@F1", _ops)],
    cf=[("@F6", '=LEFT(@F6,1)="✔"', "good"), ("@F6", '=LEFT(@F6,1)="✘"', "bad")], ok_empty=["F3"])]

_ln6 = "Table.SelectRows(Typed, each [LOS] > 5)"
_chk6 = [("Ends with the closing )", '=IF(RIGHT(TRIM(@$F$1),1)=")","✔","✘ the line must end with )")'),
         ("Function name in exact case", '=IF(ISNUMBER(FIND("Table.SelectRows",@$F$1)),"✔","✘ M is case-sensitive: Table.SelectRows")'),
         ("Brackets ( ) balance", '=IF(LEN(SUBSTITUTE(@$F$1,"(",""))=LEN(SUBSTITUTE(@$F$1,")","")),"✔","✘ "&(LEN(@$F$1)-LEN(SUBSTITUTE(@$F$1,"(","")))&" ( but "&(LEN(@$F$1)-LEN(SUBSTITUTE(@$F$1,")","")))&" )")'),
         ("Column name in [square brackets]", '=IF(AND(ISNUMBER(FIND("[",@$F$1)),ISNUMBER(FIND("]",@$F$1))),"✔","✘ write the column as [LOS]")'),
         ("each, in lower case", '=IF(ISNUMBER(FIND("each ",@$F$1)),"✔","✘ each (lower case) starts the row test")'),
         ("Builds on the previous step, Typed", '=IF(ISNUMBER(FIND("(Typed,",SUBSTITUTE(@$F$1," ",""))),"✔","✘ the first argument must be Typed")')]
_g296 = [[SP("Formula-bar line (after the =)"), None, None, None, IN(_ln6, text=True, span=4)],
         [None],
         [H("Check", span=4), None, None, None, H("Result", span=4)]]
for lab, f in _chk6:
    _g296.append([C(lab, span=4), None, None, None, OUT(f, span=4)])
_g296 += [[None],
          [SP("Verdict"), None, None, None, OUT(f'=IF(COUNTIF(@F4:@F9,"✔")=6,"✔ press Enter: the step runs","✘ fix "&(6-COUNTIF(@F4:@F9,"✔"))&" problem(s) first")', span=4)],
          [SP("Rows it keeps (number after >)"), None, None, None,
           OUT('=IF(LEFT(@F11,1)<>"✔","–",IFERROR(COUNTIF(tM[LOS],">"&VALUE(TRIM(SUBSTITUTE(MID(@F1,FIND(">",@F1)+1,20),")","")))),"–"))', ans=_k95(">", 5))]]
I["2.9.6"] = [LV("Formula-bar linter: check an edit before pressing Enter", _g296, [
    ("Read the checks", f"All ✔: the edit from 7 to 5 keeps {_k95('>', 5)} rows of tM, as the step above says"),
    ("Delete the last ) in @F1", "✘ twice: it no longer ends with ), and 2 ( but 1 ). Power Query would refuse it"),
    ("Type table.selectrows(Typed, each [LOS] > 5)", "✘ case: M will not recognise the name"),
    ("Type Table.SelectRows(Typed, each [LOS] > 3)", f"✔, {_k95('>', 3)} rows"),
    ("In Power Query, click the Long step and make the same edit in the formula bar", "Same row count, and no other step changes"),
], reset=f"Reset: type {_ln6} in @F1", cf=[("@F4:@F9", '=@F4="✔"', "good"), ("@F4:@F9", '=LEFT(@F4,1)="✘"', "bad"),
                                            ("@F11", '=LEFT(@F11,1)="✔"', "good"), ("@F11", '=LEFT(@F11,1)="✘"', "bad")])]

_rn = ["Applied Steps > Rename", "Typed by hand on one line"]
_nm7 = 'IF(ISNUMBER(FIND(" ",@$F$2)),"#"""&@$F$2&"""",@$F$2)'
_g297 = [[SP("Comment for the filter step"), None, None, None, IN("keep stays over a week", text=True, span=4)],
         [SP("Rename step Long to"), None, None, None, IN("Long", text=True, span=2)],
         [SP("How was it renamed?"), None, None, None, IN(_rn[0], span=3)],
         [None],
         [H("Advanced Editor", span=8)],
         [C(_LET[0], span=8)], [C(_LET[1], span=8)], [C(_LET[2], span=8)],
         [OUT('=IF(@F1="","","    // "&@F1)', span=8)],
         [OUT(f'="    "&{_nm7}&" = Table.SelectRows(Typed, each [LOS] > 7)"', span=8)],
         [C("in", span=8)],
         [OUT(f'="    "&IF(@F3="{_rn[0]}",{_nm7},"Long")', span=8)],
         [None],
         [SP("Done"), None, None, None,
          OUT(f'=IF(OR(@F3="{_rn[0]}",@F2="Long"),"✔ the query runs: {_k95(">", 7)} rows","✘ Expression.Error: The name \'Long\' wasn\'t recognized")', span=4, wrap=True)]]
I["2.9.7"] = [LV("Advanced Editor: comments, and renaming a step safely", _g297, [
    ("Read lines @B9 and @B10", "// starts a comment. Power Query ignores it; the next person reads WHY the step exists"),
    ("Type Long Stays in @F2", "#\"Long Stays\" in BOTH places: names with spaces are wrapped in #\"…\", and Rename updates every reference"),
    ("Change @F3 to Typed by hand on one line", "✘ the in line still says Long, which no longer exists"),
    ("Open the 2.9.5 query > Advanced Editor. Type the comment line above the Long step, Done", "The comment is saved; the result is unchanged"),
], reset=f"Reset: keep stays over a week in @F1; Long in @F2; {_rn[0]} in @F3", dv=[("@F3", _rn)],
    cf=[("@F14", '=LEFT(@F14,1)="✔"', "good"), ("@F14", '=LEFT(@F14,1)="✘"', "bad")])]

_tr = [("TRIM", "Text", "Text.Trim", 'Text.Trim("  Iroko ") = "Iroko"'),
       ("PROPER", "Text", "Text.Proper", 'Text.Proper("ADAEZE OKAFOR") = "Adaeze Okafor"'),
       ("LEFT", "Text", "Text.Start", 'Text.Start("MSH-2001", 3) = "MSH"'),
       ("LEN", "Text", "Text.Length", 'Text.Length("Iroko") = 5'),
       ("SUM", "List", "List.Sum", "List.Sum({7, 6, 6, 7, 7}) = 33"),
       ("MAX", "List", "List.Max", "List.Max({7, 6, 6, 7, 7}) = 7"),
       ("AVERAGE", "List", "List.Average", "List.Average({7, 6, 6, 7, 7}) = 6.6"),
       ("ROUND", "Number", "Number.Round", "Number.Round(5.66, 1) = 5.7"),
       ("YEAR", "Date", "Date.Year", "Date.Year(#date(2025, 3, 14)) = 2025"),
       ("IF", "(keyword)", "if … then … else", 'if [LOS] > 7 then "Long" else "Short"'),
       ("VLOOKUP", "Table", "Table.NestedJoin (Merge Queries)", 'Table.NestedJoin(Orders, {"ProductID"}, Products, {"ProductID"}, "P", JoinKind.LeftOuter)')]
_xf = [t[0] for t in _tr]
_pk = lambda j: f"INDEX({_arr([t[j] for t in _tr])},MATCH(@F1,{_arr(_xf)},0))"
_st8 = [7, 6, 6, 7, 7]
_g298 = [[SP("Excel function"), None, None, None, IN("TRIM", span=2)],
         [SP("Class guess: which M family?"), None, None, None, IN(None, span=2)],
         [SP("Family"), None, None, None, OUT(f'=IF(@F2="","?",IF(@F2={_pk(1)},"✔ ","✘ ")&{_pk(1)})', span=2, ans="?")],
         [SP("M twin"), None, None, None, OUT(f'=IF(@F2="","?",{_pk(2)})', span=3, ans="?")],
         [SP("Example"), None, None, None, OUT(f'=IF(@F2="","?",{_pk(3)})', span=4, wrap=True, ans="?")],
         [None],
         [C("Five stays"), IN(_st8[0], "int"), IN(_st8[1], "int"), IN(_st8[2], "int"), IN(_st8[3], "int"), IN(_st8[4], "int")],
         [H("M expression", span=5), None, None, None, None, H("Result", span=2)]]
_lst = '"{"&@C7&", "&@D7&", "&@E7&", "&@F7&", "&@G7&"})"'
for fn, xl in [("List.Sum", "SUM"), ("List.Max", "MAX"), ("List.Count", "COUNT"), ("List.Average", "AVERAGE")]:
    _g298.append([OUT(f'="= {fn}("&{_lst}', span=5), None, None, None, None, OUT(f"={xl}(@C7:@G7)", span=2)])
I["2.9.8"] = [LV("Excel → M translator, and live List functions", _g298, [
    ("TRIM in @F1. The class guesses the family in @F2", "Text: Text.Trim. The family says what the function works on"),
    ("Pick SUM, then guess", "List, not Number: M adds up a LIST of values, List.Sum"),
    ("Pick IF, then VLOOKUP", "if … then … else is a lower-case keyword, not a function; VLOOKUP's twin is a Merge (Table.NestedJoin)"),
    ("Change one stay in @C7:@G7 to 16", "The M expressions and results update together"),
    ("In Power Query: New Source > Blank Query, paste one expression from @B9:@B12 into the formula bar, Enter", "The same result as column G"),
], reset="Reset: TRIM in @F1; delete @F2; 7, 6, 6, 7, 7 in @C7:@G7", dv=[("@F1", _xf), ("@F2", ["Text", "Number", "List", "Date", "Table", "(keyword)"])],
    cf=[("@F3", '=LEFT(@F3,1)="✔"', "good"), ("@F3", '=LEFT(@F3,1)="✘"', "bad")], ok_empty=["F2"])]

_bk = "(IF(ABS(@F5*10^@F6-TRUNC(@F5*10^@F6))=0.5,(TRUNC(@F5*10^@F6)+IF(MOD(TRUNC(@F5*10^@F6),2)=0,0,SIGN(@F5)))/10^@F6,ROUND(@F5,@F6)))"
_g299 = [[SP("Text"), None, None, None, IN("MSH-2001", text=True, span=2)],
         [SP("Position"), None, None, None, IN(1, "int")],
         [SP("How many characters"), None, None, None, IN(3, "int")],
         [SP("Find"), None, None, None, IN("-", text=True)],
         [SP("Number"), None, None, None, IN(2.5)],
         [SP("Decimals"), None, None, None, IN(0, "int")],
         [None],
         [H("M expression", span=2), None, H("M gives"), H("Excel formula", span=2), None, H("Excel gives"), H("Same?")]]
_rows9 = [('"Text.Middle("""&@F1&""", "&@F2&", "&@F3&")"', '=IFERROR(MID(@F1,@F2+1,@F3),"error")', '"=MID("""&@F1&""", "&@F2&", "&@F3&")"', '=IFERROR(MID(@F1,@F2,@F3),"error: #VALUE!")'),
          ('"Text.Start("""&@F1&""", "&@F3&")"', "=LEFT(@F1,@F3)", '"=LEFT("""&@F1&""", "&@F3&")"', "=LEFT(@F1,@F3)"),
          ('"Text.PositionOf("""&@F1&""", """&@F4&""")"', "=IFERROR(FIND(@F4,@F1)-1,-1)", '"=FIND("""&@F4&""", """&@F1&""")"', '=IFERROR(FIND(@F4,@F1),"error: #VALUE!")'),
          ('"Number.Round("&@F5&", "&@F6&")"', "=" + _bk, '"=ROUND("&@F5&", "&@F6&")"', "=ROUND(@F5,@F6)"),
          ('"Text.Length("""&@F1&""")"', "=LEN(@F1)", '"=LEN("""&@F1&""")"', "=LEN(@F1)")]
_a299 = len(_g299) + 1
for me, mr, xe, xr in _rows9:
    r = len(_g299) + 1
    _g299.append([OUT("=" + me, span=2), None, OUT(mr), OUT("=" + xe, span=2), None, OUT(xr),
                  OUT(f'=IF(@D{r}=@G{r},"✔ same","⚠ differs")')])
_b299 = len(_g299)
I["2.9.9"] = [LV("Same idea, different answer: M vs Excel side by side", _g299, [
    ("Read the Text.Middle row", "M gives SH-, Excel gives MSH: M counts positions from 0, Excel from 1"),
    ("Change @F2 to 0", "M gives MSH; Excel's MID gives an error, because it has no position 0"),
    ("Read the PositionOf row, then type / in @F4", "3 vs 4 (0-based again). Not found: M gives −1, Excel gives #VALUE!"),
    ("Read the Number.Round row: 2.5 to 0 decimals", "M gives 2, Excel gives 3: M rounds a half to the EVEN number (banker's rounding)"),
    ("Change @F5 to 3.5, then 5.66 with @F6 = 1", "4 and 4; 5.7 and 5.7. Only exact halves differ. Number.Round(x, 0, RoundingMode.AwayFromZero) matches Excel"),
], reset="Reset: MSH-2001, 1, 3, -, 2.5, 0 in @F1:@F6",
    cf=[(f"@H{_a299}:@H{_b299}", f'=LEFT(@H{_a299},1)="⚠"', "bad"), (f"@H{_a299}:@H{_b299}", f'=LEFT(@H{_a299},1)="✔"', "good")])]

_m = B("2.9.5")
_gcol = 'IF(@$F$2="Ward",tM[Ward],tM[Diagnosis])'
def _grp(th, by):
    s = _m[_m.LOS > th]
    return list(dict.fromkeys(s[by])), s[by].value_counts()
_gv, _gc = _grp(5, "Ward")
_rmv = ["(none)", "Bill", "Diagnosis"]
_g2910 = [[SP("Keep LOS above"), None, None, None, IN(5, "int")],
          [SP("Group by"), None, None, None, IN("Ward", span=2)],
          [SP("Remove a column first"), None, None, None, IN("(none)", span=2)],
          [None],
          [H("Step = Table function (previous step, …)", span=5), None, None, None, None, H("Rows out"), H("Columns out")],
          [C('Source = Excel.CurrentWorkbook(){[Name="tM"]}[Content]', span=5), None, None, None, None, OUT("=COUNTA(tM[PatientID])", "int"), C(5)],
          [OUT('="Filtered = Table.SelectRows(Source, each [LOS] > "&@F1&")"', span=5), None, None, None, None,
           OUT('=COUNTIF(tM[LOS],">"&@F1)', "int", ans=int((_m.LOS > 5).sum())), C(5)],
          [OUT('=IF(@F3="(none)","Removed = Filtered","Removed = Table.RemoveColumns(Filtered, {"""&@F3&"""})")', span=5), None, None, None, None,
           OUT("=@G7", "int", ans=int((_m.LOS > 5).sum())), OUT('=5-(@F3<>"(none)")', "int")],
          [OUT('="Grouped = Table.Group(Removed, {"""&@F2&"""}, {{""Patients"", each Table.RowCount(_), Int64.Type}})"', span=5, wrap=True), None, None, None, None,
           OUT('=IF(@F3=@F2,"✘ error",IF(@G8=0,0,ROWS(UNIQUE(FILTER(' + _gcol + ',tM[LOS]>@F1)))))', "int", dyn=True, ans=len(_gv)),
           OUT('=IF(@F3=@F2,"–",2)', "int")],
          [None],
          [SP("Result of Grouped"), None, None, None,
           OUT('=IF(@F3=@F2,"✘ Expression.Error: The column \'"&@F2&"\' of the table wasn\'t found","✔ a new table, one row per "&LOWER(@F2))', span=4, wrap=True)],
          [H("Group", span=2), None, H("Patients")]]
_a2910 = len(_g2910) + 1
for k in range(1, 8):
    v = _gv[k - 1] if k <= len(_gv) else ""
    _g2910.append([OUT(f'=IF(LEFT(@$F$11,1)<>"✔","",IFERROR(INDEX(UNIQUE(FILTER({_gcol},tM[LOS]>@$F$1)),{k}),""))', span=2, dyn=True, ans=v), None,
                   OUT(f'=IF(@B{_a2910 + k - 1}="","",COUNTIFS({_gcol},@B{_a2910 + k - 1},tM[LOS],">"&@$F$1))', "int", dyn=True, ans=int(_gc[v]) if v else "")])
_d7 = _grp(5, "Diagnosis")[0]
I["2.9.10"] = [LV("Table in, table out: a four-step pipeline on tM", _g2910, [
    ("Read the pipeline", f"15 → {int((_m.LOS > 5).sum())} → {int((_m.LOS > 5).sum())} rows → {len(_gv)} wards. Each step takes the table from the step before and returns a new table"),
    ("Change @F1 to 7", f"{int((_m.LOS > 7).sum())} rows → {len(_grp(7, 'Ward')[0])} group: only Mahogany has stays over a week"),
    ("Back to 5. Change @F2 to Diagnosis", f"{len(_d7)} diagnoses; Hypertension has the most stays over 5 days"),
    ("Now set @F3 to Diagnosis as well", "✘ Group By cannot find Diagnosis: the step before removed it. Step ORDER matters"),
    ("Set @F3 to Bill", "✔ again: Columns out drops to 4 and the grouping still works"),
], reset="Reset: 5 in @F1; Ward in @F2; (none) in @F3", dv=[("@F2", ["Ward", "Diagnosis"]), ("@F3", _rmv)],
    cf=[("@F11", '=LEFT(@F11,1)="✔"', "good"), ("@F11", '=LEFT(@F11,1)="✘"', "bad")])]
assert _grp(5, "Diagnosis")[1].idxmax() == "Hypertension" and len(_grp(7, "Ward")[0]) == 1

d = B("2.9.11")
_kc = ["lower case (if then else)", "Capitalised (If Then Else)"]
_kw = lambda w: f'IF(@$F$4="{_kc[0]}","{w}","{w.capitalize()}")'
_expr = ('=' + _kw("if") + '&" [LOS] > "&@F1&" "&' + _kw("then") + '&" ""Long"" "&' + _kw("else") +
         '&IF(@F2="Yes"," "&' + _kw("if") + '&" [LOS] >= "&@F3&" "&' + _kw("then") + '&" ""Medium"" "&' + _kw("else") + ',"")&" ""Short"""')
_g2911 = [[SP("Long if LOS is above"), None, None, None, IN(7, "int")],
          [SP("Add a Medium band?"), None, None, None, IN("No")],
          [SP("Medium from LOS"), None, None, None, IN(5, "int")],
          [SP("Keyword case"), None, None, None, IN(_kc[0], span=3)],
          [None],
          [SP("Custom Column dialog: paste this"), None, None, None, OUT(_expr, span=4, wrap=True)],
          [SP("Formula bar shows"), None, None, None, OUT('="= Table.AddColumn(Source, ""Stay"", each "&@F6&")"', span=4, wrap=True)],
          [SP("Will it run?"), None, None, None, OUT(f'=IF(@F4="{_kc[0]}","✔ yes","✘ no: M keywords are lower case; If is read as a name")', span=4)],
          [None],
          [H("PatientID", span=2), None, H("LOS"), H("Stay (preview)", span=2), None, H("Long"), H("Medium"), H("Short")]]
_a2911 = len(_g2911) + 1
_lc = lambda th, mid=None: ["Long" if x > th else ("Medium" if mid is not None and x >= mid else "Short") for x in d.LOS]
for k in range(1, len(d) + 1):
    r = len(_g2911) + 1
    row = [OUT(f"=INDEX({{PatientID:}},{k})", span=2), None, OUT(f"=INDEX({{LOS:}},{k})", "int"),
           OUT(f'=IF(@D{r}>@$F$1,"Long",IF(AND(@$F$2="Yes",@D{r}>=@$F$3),"Medium","Short"))', span=2), None]
    if k == 1:
        row += [OUT(f'=COUNTIF(@E{_a2911}:@E{_a2911 + len(d) - 1},"Long")', "int"), OUT(f'=COUNTIF(@E{_a2911}:@E{_a2911 + len(d) - 1},"Medium")', "int"),
                OUT(f'=COUNTIF(@E{_a2911}:@E{_a2911 + len(d) - 1},"Short")', "int")]
    _g2911.append(row)
_b2911 = _a2911 + len(d) - 1
_l7, _l75, _l76 = _lc(7), _lc(7, 5), _lc(7, 6)
I["2.9.11"] = [LV("Custom-column builder: preview it here, paste it there", _g2911, [
    ("Read @F6 and the preview", f"{_l7.count('Long')} Long, {_l7.count('Short')} Short: the M formula from the slide"),
    ("Change @F2 to Yes", f"else if adds a middle band: {_l75.count('Long')} Long, {_l75.count('Medium')} Medium, {_l75.count('Short')} Short"),
    ("Change @F3 to 6", f"{_l76.count('Medium')} Medium: one number moves the band edge"),
    ("Change @F4 to Capitalised", "✘ If, Then and Else are not M keywords"),
    ("Back to lower case. Load tM into Power Query > Add Column > Custom Column, name it Stay, paste @F6, OK", "The new column matches the preview row for row; then delete the query"),
], reset="Reset: 7 in @F1; No in @F2; 5 in @F3; lower case in @F4", dv=[("@F2", ["No", "Yes"]), ("@F4", _kc)],
    cf=[(f"@E{_a2911}:@E{_b2911}", f'=@E{_a2911}="Long"', "bad"), (f"@E{_a2911}:@E{_b2911}", f'=@E{_a2911}="Medium"', "pick"),
        ("@F8", '=LEFT(@F8,1)="✔"', "good"), ("@F8", '=LEFT(@F8,1)="✘"', "bad")])]


# ---------------------------------------------------------------- 2.10 PivotTables, part 1
_S = lambda c: f"tSales[{c}]"
_ch = lambda cell, opts: f"CHOOSE(MATCH({cell},{_arr(opts)},0),{','.join(_S(o) for o in opts)})"
_ts = B("2.10.1")
_srt = lambda xs: sorted(set(xs), key=lambda v: str(v).lower())
_stores = _srt(_ts.Store)

_f101 = ["Zone", "Category", "Store", "Payment"]
_c101 = _ch("@$F$1", _f101)
_v101 = _ch("@$F$2", ["Sales", "Qty"])
_z = _ts.groupby("Zone").Sales.sum()
_g2101 = [[SP("Rows field"), None, None, None, IN("Zone", span=2)],
          [SP("Values field (Sum of …)"), None, None, None, IN("Sales", span=2)],
          [SP("Class guess: how many summary rows?"), None, None, None, IN(None, "int")],
          [None],
          [SP("Raw table rows (DATA)"), None, None, None, OUT(f"=COUNTA({_S('OrderID')})", "int")],
          [SP("Summary rows (INFORMATION)"), None, None, None,
           OUT(f'=IF(@F3="","?",ROWS(UNIQUE({_c101}))&IF(@F3=ROWS(UNIQUE({_c101}))," ✔ right"," ✘ you said "&@F3))', dyn=True, ans="?", span=2)],
          [None],
          [H("Item", span=2), None, H("Total", span=2), None, H("Share"), H("Bar", span=3)]]
_a2101 = len(_g2101) + 1
_zi = _srt(_ts.Zone)
for k in range(1, 9):
    r = len(_g2101) + 1
    v = _zi[k - 1] if k <= len(_zi) else ""
    t = int(_z[v]) if v else ""
    _g2101.append([OUT(f'=IFERROR(INDEX(SORT(UNIQUE({_c101})),{k}),"")', span=2, dyn=True, ans=v), None,
                   OUT(f'=IF(@B{r}="","",SUMIFS({_v101},{_c101},@B{r}))', "#,##0", span=2, dyn=True, ans=t), None,
                   OUT(f'=IF(@B{r}="","",@D{r}/SUM({_v101}))', "pct", dyn=True, ans=(t / _ts.Sales.sum()) if v else ""),
                   OUT(f'=IF(@B{r}="","",REPT("█",ROUND(@F{r}*30,0)))', "bar", span=3, dyn=True, ans=("█" * round(t / _ts.Sales.sum() * 30)) if v else "")])
_b2101 = len(_g2101)
_g2101 += [[None], [SP("Summary total = raw total?"), None, None, None,
                    OUT(f'=IF(SUM(@D{_a2101}:@D{_b2101})=SUM({_v101}),"✔ "&TEXT(SUM({_v101}),"#,##0")&" in both: nothing lost","✘")', span=4, dyn=True,
                        ans=f"✔ {_ts.Sales.sum():,} in both: nothing lost")]]
I["2.10.1"] = [LV("80 rows in, a handful out: what a PivotTable does", _g2101, [
    ("Ask: 80 orders summarised by zone gives how many rows? Type the class's guess in @F3", f"{len(_zi)}: one row per zone"),
    ("Read the summary", f"South-West ₦{int(_z['South-West']):,}, the same as the INFORMATION table above; the check says nothing was lost"),
    ("Change @F1 to Store, then Payment", f"{len(_stores)} rows, then {_ts.Payment.nunique()}: the same 80 orders answer a different question"),
    ("Change @F2 to Qty", f"Units instead of naira: {int(_ts.Qty.sum())} items in total"),
    ("Ask: what did we type to get this?", "Nothing per row. A PivotTable does this with drags; 2.10.5 builds the real one"),
], reset="Reset: Zone in @F1; Sales in @F2; delete @F3", dv=[("@F1", _f101), ("@F2", ["Sales", "Qty"])], ok_empty=["F3"])]

_q102 = [("Sales by store", "Store", "", "sum", 2), ("Sales by category", "Category", "", "sum", 2), ("Orders by payment method", "Payment", "", "count", 2),
         ("Average order by zone", "Zone", "", "avg", 3), ("Sales by store AND category", "Store", "Category", "sum", 3)]
def _ans102(rf, cf, ag):
    if cf:
        g = _ts.groupby([rf, cf]).Sales.sum()
        return None, int(g.max()), _ts[rf].nunique() * _ts[cf].nunique()
    g = _ts.groupby(rf).Sales.agg({"sum": "sum", "count": "count", "avg": "mean"}[ag])
    return g.idxmax(), g.max(), _ts[rf].nunique()
_qn = [q[0] for q in _q102]
def _big(rf, cf, ag):
    u = f"UNIQUE({_S(rf)})"
    if cf:
        return f"MAX(SUMIFS({_S('Sales')},{_S(rf)},{u},{_S(cf)},TRANSPOSE(UNIQUE({_S(cf)}))))"
    return {"sum": f"MAX(SUMIFS({_S('Sales')},{_S(rf)},{u}))", "count": f"MAX(COUNTIFS({_S(rf)},{u}))", "avg": f"MAX(AVERAGEIFS({_S('Sales')},{_S(rf)},{u}))"}[ag]
def _who(rf, cf, ag):
    if cf:
        return '"(one cell of the grid)"'
    u = f"UNIQUE({_S(rf)})"
    arr = {"sum": f"SUMIFS({_S('Sales')},{_S(rf)},{u})", "count": f"COUNTIFS({_S(rf)},{u})", "avg": f"AVERAGEIFS({_S('Sales')},{_S(rf)},{u})"}[ag]
    return f"INDEX({u},MATCH({_big(rf, cf, ag)},{arr},0))"
_hand = {"sum": '"=SUMIFS(tSales[Sales], tSales[{0}], ""…"")"', "count": '"=COUNTIFS(tSales[{0}], ""…"")"', "avg": '"=AVERAGEIFS(tSales[Sales], tSales[{0}], ""…"")"'}
_mq = f"MATCH(@F1,{_arr(_qn)},0)"
_a0 = _ans102(*_q102[0][1:4])
_g2102 = [[SP("The manager asks"), None, None, None, IN(_qn[0], span=4)],
          [None],
          [SP("Answer: the biggest item"), None, None, None, OUT(f"=CHOOSE({_mq}," + ",".join(_who(*q[1:4]) for q in _q102) + ")", span=2, dyn=True, ans=_a0[0])],
          [SP("…and its value"), None, None, None, OUT(f"=CHOOSE({_mq}," + ",".join(_big(*q[1:4]) for q in _q102) + ")", "#,##0", span=2, dyn=True, ans=int(_a0[1]))],
          [None],
          [H("", span=4), None, None, None, H("By formulas", span=2), None, H("By PivotTable", span=2)],
          [C("Cells to build", span=4), None, None, None,
           OUT(f"=CHOOSE({_mq}," + ",".join(str(_ans102(*q[1:4])[2]) for q in _q102) + ")", "int", span=2), None,
           OUT(f"=CHOOSE({_mq}," + ",".join(str(q[4]) for q in _q102) + ")&\" drags\"", span=2)],
          [C("What you type", span=4), None, None, None,
           OUT(f"=CHOOSE({_mq}," + ",".join(_hand[q[3]].replace("{0}", q[1]) if not q[2] else '"=SUMIFS(tSales[Sales], tSales[Store], ""…"", tSales[Category], ""…"")"' for q in _q102) + ")", span=2, wrap=True, ans='=SUMIFS(tSales[Sales], tSales[Store], "…")'), None,
           OUT(f"=CHOOSE({_mq}," + ",".join(_x(s) for s in ["Store → Rows, Sales → Values", "Category → Rows, Sales → Values", "Payment → Rows, OrderID → Values (Count)",
                                                             "Zone → Rows, Sales → Values, then Average", "Store → Rows, Category → Columns, Sales → Values"]) + ")", span=2, wrap=True)],
          [C("When the question changes", span=4), None, None, None, C("rewrite every formula", span=2), None, C("untick one field, tick another", span=2)]]
_r = {q[0]: _ans102(*q[1:4]) for q in _q102}
I["2.10.2"] = [LV("The manager's questions: formulas vs a PivotTable", _g2102, [
    ("Read the answer and the two columns", f"{_r['Sales by store'][0]} leads with ₦{int(_r['Sales by store'][1]):,}. By hand: {_r['Sales by store'][2]} SUMIFS cells; by PivotTable: 2 drags"),
    ("Change @F1 to Average order by zone", f"{_r['Average order by zone'][0]}, ₦{_r['Average order by zone'][1]:,.0f} a sale: AVERAGEIFS by hand, one setting in a PivotTable"),
    ("Change @F1 to Sales by store AND category", f"{_r['Sales by store AND category'][2]} cells by hand; the biggest cell is ₦{int(_r['Sales by store AND category'][1]):,}. Still 3 drags"),
    ("In the PivotTable from 2.10.5: untick Store, tick Category", "The question changes in a second: this is why analysts explore with PivotTables"),
], reset=f"Reset: {_qn[0]} in @F1", dv=[("@F1", _qn)])]

_h3 = ["OrderID", "Store", "Category", "Sales"]
_g2103 = [[H("Sample of tSales: break it, then watch the checks", span=8)],
          [IN(h, text=True) for h in _h3]]
for i in range(6):
    x = _ts.iloc[i]
    _g2103.append([IN(x.OrderID, text=True), IN(x.Store, text=True), IN(x.Category, text=True), IN(int(x.Sales), "#,##0")])
_hd3, _d3a, _d3b = "@B2:@E2", 3, 8
_rng3 = f"@B{_d3a}:@E{_d3b}"
_c3 = lambda c: f"@{c}{_d3a}:@{c}{_d3b}"
_chk3 = [("Every column has a header", f'=IF(COUNTA({_hd3})=4,"✔","✘ blank header: The PivotTable field name is not valid")'),
         ("Header names are unique", f'=IF(SUMPRODUCT((@B2:@E2<>"")/COUNTIF(@B2:@E2,@B2:@E2&""))=COUNTA({_hd3}),"✔","✘ duplicate: the second one becomes "&@E2&"2")'),
         ("No blank rows", f'=IF(SUMPRODUCT(--(({_c3("B")}<>"")+({_c3("C")}<>"")+({_c3("D")}<>"")+({_c3("E")}<>"")=0))=0,"✔","✘ blank row: a range stops there; rows below are left out")'),
         ("No blank Sales cells", f'=IF(SUMPRODUCT(--(({_c3("B")}<>"")+({_c3("C")}<>"")+({_c3("D")}<>"")>0)*({_c3("E")}=""))=0,"✔","✘ blank Sales: the PivotTable shows Count of Sales")'),
         ("Sales are real numbers", f'=IF(COUNTA(@E{_d3a}:@E{_d3b})=COUNT(@E{_d3a}:@E{_d3b}),"✔","✘ text in Sales: Count instead of Sum")'),
         ("No total row inside the data", f'=IF(COUNTIF(@B{_d3a}:@B{_d3b},"*total*")=0,"✔","✘ a total row is counted as an order: sales double")')]
_g2103.append([None])
_a3 = len(_g2103) + 1
for lab, f in _chk3:
    _g2103.append([C(lab, span=3), None, None, OUT(f, span=5, wrap=True)])
_b3 = len(_g2103)
_g2103 += [[None], [SP("Pivot-ready?"), None, None, None, OUT(f'=IF(COUNTIF(@E{_a3}:@E{_b3},"✔")={len(_chk3)},"✔ yes: Insert > PivotTable","✘ fix "&({len(_chk3)}-COUNTIF(@E{_a3}:@E{_b3},"✔"))&" thing(s) first")', span=4)]]
I["2.10.3"] = [LV("Is it pivot-ready? Break the table and watch the checks", _g2103, [
    ("Read the checks", "All ✔: one header row, unique names, no gaps, numbers as numbers"),
    ("Delete the header Category (@D2)", "✘ The PivotTable field name is not valid: Excel's real message. Retype Category"),
    ("Type Sales in @D2", "✘ duplicate: Excel would rename it Sales2. Retype Category"),
    (f"Clear the SM-1003 row (select @B{_d3a + 2}:@E{_d3a + 2}, Delete)", "✘ blank row. Undo with Ctrl+Z"),
    (f"Type n/a in @E{_d3a + 1}, then Total in @B{_d3b}", "✘ text in Sales; ✘ total row. Each one silently breaks the summary"),
], reset="Reset: Ctrl+Z until every check is ✔ (or retype the headers OrderID, Store, Category, Sales)",
    cf=[(f"@E{_a3}:@E{_b3}", f'=@E{_a3}="✔"', "good"), (f"@E{_a3}:@E{_b3}", f'=LEFT(@E{_a3},1)="✘"', "bad")])]

_ar = ["Rows", "Columns", "Values", "Filters", "(not used)"]
_q104 = [("Sales of each store, split by category, Card payments only", [("Store", "Rows"), ("Category", "Columns"), ("Sales", "Values"), ("Payment", "Filters")]),
         ("Number of orders per payment method, zones across the top", [("Payment", "Rows"), ("Zone", "Columns"), ("OrderID", "Values"), ("Category", "(not used)")]),
         ("Monthly sales trend for Electronics only", [("OrderDate", "Rows"), ("Sales", "Values"), ("Category", "Filters"), ("Store", "(not used)")])]
_qn4 = [q[0] for q in _q104]
_m4 = f"MATCH(@$F$1,{_arr(_qn4)},0)"
_g2104 = [[SP("Question"), None, None, None, IN(_qn4[0], span=4)],
          [None],
          [H("Field", span=2), None, H("Class: which area?", span=2), None, H("✔ / ✘")]]
_a4 = len(_g2104) + 1
for j in range(4):
    r = len(_g2104) + 1
    _g2104.append([OUT(f"=CHOOSE({_m4}," + ",".join(_x(q[1][j][0]) for q in _q104) + ")", span=2), None, IN(None, span=2), None,
                   OUT(f'=IF(@D{r}="","",IF(@D{r}=CHOOSE({_m4},' + ",".join(_x(q[1][j][1]) for q in _q104) + '),"✔","✘"))', ans="")])
_b4 = len(_g2104)
_lay = lambda a: f'=TEXTJOIN(", ",TRUE,IF(@D{_a4}:@D{_b4}="{a}",@B{_a4}:@B{_b4},""))'
_g2104 += [[None], [H("The Field List, as the class built it", span=8)],
           [C("Filters", span=2), None, OUT(_lay("Filters"), span=2, dyn=True, ans=""), None, C("Columns"), OUT(_lay("Columns"), span=2, dyn=True, ans="")],
           [C("Rows", span=2), None, OUT(_lay("Rows"), span=2, dyn=True, ans=""), None, C("Values"), OUT(_lay("Values"), span=2, dyn=True, ans="")],
           [None], [SP("Score"), None, None, None, OUT(f'=COUNTIF(@F{_a4}:@F{_b4},"✔")&" / 4"', ans="0 / 4")]]
I["2.10.4"] = [LV("Drag where? Put each field in its area", _g2104, [
    ("Read the question. The class says where each field goes; pick it in column D", "✔ / ✘, and the four-area sketch fills in like the real Field List"),
    ("Discuss the ✘s", "Rows go down, Columns across, Values are the numbers, Filters cut the whole report"),
    ("Pick the second question, clear column D, play again", "Category is not needed: (not used) is a valid answer. OrderID in Values gives a Count"),
    ("Third question", "Dates in Rows give the trend (grouped by month in 2.10.11); Electronics only = Category in Filters"),
    ("Build the first answer in the real PivotTable", "Same layout as the sketch"),
], reset=f"Reset: {_qn4[0]} in @F1; delete @D{_a4}:@D{_b4}", dv=[("@F1", _qn4), (f"@D{_a4}:@D{_b4}", _ar)],
    cf=[(f"@F{_a4}:@F{_b4}", f'=@F{_a4}="✔"', "good"), (f"@F{_a4}:@F{_b4}", f'=@F{_a4}="✘"', "bad")], ok_empty=[f"D{r}" for r in range(_a4, _b4 + 1)])]

_ss = _ts.groupby("Store").Sales
I["2.10.5"] = [LV("Build it, then prove it: check the PivotTable against a formula", [
    [SP("Store to check"), None, None, None, IN("Lekki", span=2)],
    [SP("Type what your PivotTable shows for it"), None, None, None, IN(None, "#,##0", span=2)],
    [SP("Formula check =SUMIFS(…)", text=False), None, None, None, OUT(f"=SUMIFS({_S('Sales')},{_S('Store')},@F1)", "#,##0", span=2)],
    [SP("Verdict"), None, None, None,
     OUT(f'=IF(@F2="","?",IF(@F2=@F3,"✔ the PivotTable is right",IF(@F2=COUNTIFS({_S("Store")},@F1),"✘ that is a COUNT: Value Field Settings > Sum","✘ off by "&TEXT(ABS(@F2-@F3),"#,##0"))))',
         span=4, wrap=True, ans="?")],
    [None],
    [SP("Type the PivotTable's Grand Total"), None, None, None, IN(None, "#,##0", span=2)],
    [SP("Verdict"), None, None, None, OUT(f'=IF(@F6="","?",IF(@F6=SUM({_S("Sales")}),"✔ matches all 80 orders","✘ check the source range"))', span=4, ans="?")],
], [
    ("Run the PRACTICAL above: Store to Rows, Sales to Values", "Sum of Sales per store"),
    ("Type the Lekki value from the PivotTable into @F2", f"✔: ₦{int(_ss.sum()['Lekki']):,} in both"),
    (f"Type {int(_ss.count()['Lekki'])} in @F2 (as if the PivotTable said Count of Sales)", "✘ that is a COUNT: the verdict names the fix"),
    ("Type the Grand Total into @F6", f"✔ ₦{int(_ts.Sales.sum()):,}: every order is in"),
], reset="Reset: Lekki in @F1; delete @F2 and @F6", dv=[("@F1", _stores)],
    cf=[("@F4", '=LEFT(@F4,1)="✔"', "good"), ("@F4", '=LEFT(@F4,1)="✘"', "bad"), ("@F7", '=LEFT(@F7,1)="✔"', "good"), ("@F7", '=LEFT(@F7,1)="✘"', "bad")],
    ok_empty=["F2", "F6"])]

_new = [("SM-1081", "Lekki", 250000), ("SM-1082", "Garki", 90000), ("SM-1083", "Ikeja", 120000)]
_src = ["Fixed range $A$1:$I$81", "Table tSales", "Table tSales + Data Model"]
_g2106 = [[SP("PivotTable source"), None, None, None, IN(_src[0], span=3)],
          [SP("New orders added below the data (0–3)"), None, None, None, IN(3, "int")],
          [None],
          [H("New order", span=2), None, H("Store"), H("Sales"), H("Included?", span=3)]]
_a6 = len(_g2106) + 1
for j, (o, s, v) in enumerate(_new, 1):
    r = len(_g2106) + 1
    _g2106.append([IN(o, text=True, span=2), None, IN(s, text=True), IN(v, "#,##0"),
                   OUT(f'=IF({j}>@$F$2,"(not added)",IF(@$F$1="{_src[0]}","✘ outside the fixed range","✔ the table grew to include it"))', span=3)])
_b6 = len(_g2106)
_nw = f"SUMPRODUCT((ROW(@E{_a6}:@E{_b6})-ROW(@E{_a6})+1<=@F2)*@E{_a6}:@E{_b6})"
_g2106 += [[None],
           [SP("Total the data now holds"), None, None, None, OUT(f"=SUM({_S('Sales')})+{_nw}", "#,##0", span=2)],
           [SP("PivotTable total after Refresh"), None, None, None, OUT(f'=SUM({_S("Sales")})+IF(@F1="{_src[0]}",0,{_nw})', "#,##0", span=2)],
           [SP("Missing from the report"), None, None, None, OUT(f'=@F{_b6 + 2}-@F{_b6 + 3}', "#,##0", span=2)],
           [SP("Distinct Count available?"), None, None, None, OUT(f'=IF(@F1="{_src[2]}","✔ yes","✘ only with the Data Model")', span=3)]]
_nt = sum(v for _, _, v in _new)
I["2.10.6"] = [LV("Range, Table or Data Model: who sees the new orders?", _g2106, [
    ("Read the totals", f"Fixed range: ₦{_nt:,} of new sales is missing after Refresh, with no warning"),
    ("Change @F1 to Table tSales", "Missing 0: a table grows, so Refresh picks up every new row"),
    ("Change @F1 to Table tSales + Data Model", "Distinct Count unlocks (Week 3)"),
    ("In the real PivotTable: PivotTable Analyze > Change Data Source", "It says tSales, not $A$1:$I$81"),
], reset=f"Reset: {_src[0]} in @F1; 3 in @F2", dv=[("@F1", _src), ("@F2", {"validate": "integer", "criteria": "between", "minimum": 0, "maximum": 3})],
    cf=[(f"@F{_a6}:@F{_b6}", f'=LEFT(@F{_a6},1)="✘"', "bad"), (f"@F{_a6}:@F{_b6}", f'=LEFT(@F{_a6},1)="✔"', "good"),
        (f"@F{_b6 + 4}", f"=@F{_b6 + 4}>0", "bad")])]

_pair = 'SORT(UNIQUE(IF(@$F$1="Zone",CHOOSE({1,2},tSales[Zone],tSales[Store]),CHOOSE({1,2},tSales[Store],tSales[Zone]))),{1,2})'
_p7 = sorted({(z, s) for z, s in zip(_ts.Zone, _ts.Store)}, key=lambda t: (t[0].lower(), t[1].lower()))
_zt = _ts.groupby("Zone").Sales.sum(); _st = _ts.groupby("Store").Sales.sum()
_g2107 = [[SP("Outer field (first in Rows)"), None, None, None, IN("Zone", span=2)],
          [SP("Inner field"), None, None, None, OUT('=IF(@F1="Zone","Store","Zone")', span=2)],
          [None],
          [OUT("=@F1", "gen", span=2), None, OUT("=@F2", span=2), None, H("Sum of Sales", span=2), None, H("Outer subtotal", span=2)]]
_g2107[-1][0]["role"] = "head"; _g2107[-1][2]["role"] = "head"
_a7 = len(_g2107) + 1
for k in range(1, len(_p7) + 1):
    r = len(_g2107) + 1
    o, i = _p7[k - 1]
    prev = _p7[k - 2][0] if k > 1 else None
    first = k == 1 or o != prev
    oc = f"INDEX({_pair},{k},1)"
    ic = f"INDEX({_pair},{k},2)"
    newgrp = f'OR({k}=1,{oc}<>INDEX({_pair},{max(k - 1, 1)},1))'
    _g2107.append([OUT(f'=IF({newgrp},{oc},"")', span=2, dyn=True, ans=o if first else ""), None, OUT(f'="   "&{ic}', span=2, dyn=True, ans="   " + i), None,
                   OUT(f'=IF(@$F$1="Zone",SUMIFS(tSales[Sales],tSales[Zone],{oc},tSales[Store],{ic}),SUMIFS(tSales[Sales],tSales[Store],{oc},tSales[Zone],{ic}))', "#,##0", span=2,
                       dyn=True, ans=int(_st[i])), None,
                   OUT(f'=IF({newgrp},SUMIFS(tSales[Sales],IF(@$F$1="Zone",tSales[Zone],tSales[Store]),{oc}),"")', "#,##0", span=2, dyn=True, ans=int(_zt[o]) if first else "")])
_b7 = len(_g2107)
I["2.10.7"] = [LV("Which field goes first in Rows?", _g2107, [
    ("Read the outline", f"Zones, with their stores underneath: South-West ₦{int(_zt['South-West']):,} = Bodija + Ikeja + Lekki"),
    ("Change @F1 to Store", "8 subtotals, each equal to its only row: the outline adds nothing. Put the BROADER field first"),
    ("Back to Zone. Build it in the PivotTable: Zone to Rows, Store under it, Sales to Values", "The same outline, with + / − buttons to collapse each zone"),
    ("Design > Report Layout > Show in Tabular Form", "The layout of this grid: outer and inner side by side"),
], reset="Reset: Zone in @F1", dv=[("@F1", ["Zone", "Store"])],
    cf=[(f"@H{_a7}:@H{_b7}", f'=@H{_a7}<>""', "blue"), (f"@B{_a7}:@B{_b7}", f'=@B{_a7}<>""', "blue")])]

_f108 = ["Category", "Payment", "Zone"]
_c108 = _ch("@$F$1", _f108)
_ci = _srt(_ts.Category)
_cat = _ts.pivot_table(index="Store", columns="Category", values="Sales", aggfunc="sum")
_g2108 = [[SP("Columns field (Rows = Store)"), None, None, None, IN("Category", span=2)],
          [None],
          [H("Store")] + [OUT(f'=IFERROR(INDEX(SORT(UNIQUE({_c108})),{j}),"")', dyn=True, ans=_ci[j - 1] if j <= len(_ci) else "") for j in range(1, 6)] + [H("Total")]]
for c in _g2108[-1][1:6]:
    c["role"] = "head"
_a8 = len(_g2108) + 1
for k, s in enumerate(_stores):
    r = len(_g2108) + 1
    row = [C(s)]
    for j in range(1, 6):
        col = "CDEFG"[j - 1]
        v = _cat.loc[s, _ci[j - 1]] if j <= len(_ci) else None
        v = "" if v is None or v != v else int(v)
        row.append(OUT(f'=IF(@{col}$3="","",IF(SUMIFS(tSales[Sales],tSales[Store],@$B{r},{_c108},@{col}$3)=0,"",SUMIFS(tSales[Sales],tSales[Store],@$B{r},{_c108},@{col}$3)))',
                       "#,##0", dyn=True, ans=v))
    row.append(OUT(f"=SUMIFS(tSales[Sales],tSales[Store],@B{r})", "#,##0"))
    _g2108.append(row)
_b8 = len(_g2108)
_e8 = int(_cat.isna().sum().sum())
_g2108 += [[None], [SP("Empty cells in the grid"), None, None, None, OUT(f'=COUNTIF(@C{_a8}:@G{_b8},"")-IF(@G3="",{len(_stores)},0)', "int", dyn=True, ans=_e8)]]
I["2.10.8"] = [LV("Columns: a field that cuts ACROSS the rows", _g2108, [
    ("Read the grid", f"8 stores × 4 categories; {_e8} empty cells. The yellow cell is each store's best category"),
    ("Change @F1 to Payment", f"Another real grid, with {int(_ts.pivot_table(index='Store', columns='Payment', values='Sales', aggfunc='sum').isna().sum().sum())} gaps: a blank means that store never took that payment method"),
    ("Change @F1 to Zone", "Almost empty: each store sits in ONE zone. Zone does not cut across Store; it belongs above Store in Rows (2.10.7)"),
    ("In the PivotTable: Store in Rows, Category in Columns, Sales in Values", "The same grid"),
], reset="Reset: Category in @F1", dv=[("@F1", _f108)],
    cf=[(f"@C{_a8}:@G{_b8}", f'=AND(@C{_a8}<>"",@C{_a8}=MAX(@$C{_a8}:@$G{_a8}))', "pick")])]

_ag = ["Sum", "Count", "Average", "Max", "Min"]
_agf = {"Sum": "sum", "Count": "count", "Average": "mean", "Max": "max", "Min": "min"}
_g2109 = [[SP("Value Field Settings: summarise by"), None, None, None, IN("Sum", span=2)],
          [SP("The Values label reads"), None, None, None, OUT('=@F1&" of Sales"', span=2)],
          [None],
          [H("Store", span=2), None, H("Value", span=2)]]
_a9 = len(_g2109) + 1
for s in _stores:
    r = len(_g2109) + 1
    _g2109.append([C(s, span=2), None,
                   OUT(f'=CHOOSE(MATCH(@$F$1,{_arr(_ag)},0),SUMIFS(tSales[Sales],tSales[Store],@B{r}),COUNTIFS(tSales[Store],@B{r}),AVERAGEIFS(tSales[Sales],tSales[Store],@B{r}),MAXIFS(tSales[Sales],tSales[Store],@B{r}),MINIFS(tSales[Sales],tSales[Store],@B{r}))',
                       "#,##0", span=2)])
_b9 = len(_g2109)
_g2109 += [[None], [SP("Winner (first if tied)"), None, None, None, OUT(f"=INDEX(@B{_a9}:@B{_b9},MATCH(MAX(@D{_a9}:@D{_b9}),@D{_a9}:@D{_b9},0))", span=2)],
           [SP("Stores sharing the top value"), None, None, None, OUT(f"=COUNTIF(@D{_a9}:@D{_b9},MAX(@D{_a9}:@D{_b9}))", "int")]]
_w = {a: _ss.agg(_agf[a]) for a in _ag}
I["2.10.9"] = [LV("Same field, five questions: Sum, Count, Average, Max, Min", _g2109, [
    ("Read the table", f"Sum: {_w['Sum'].idxmax()} wins with ₦{int(_w['Sum'].max()):,}"),
    ("Change @F1 to Count", f"{_w['Count'].idxmax()} again, with {int(_w['Count'].max())} orders: the label now says Count of Sales"),
    ("Change @F1 to Average", f"{_w['Average'].idxmax()} wins: ₦{_w['Average'].max():,.0f} a sale. Fewer, bigger orders"),
    ("Change @F1 to Max, then Min", f"Max: {int((_w['Max'] == _w['Max'].max()).sum())} stores share ₦{int(_w['Max'].max()):,}. Min: ₦{int(_w['Min'].min()):,}, the smallest single order"),
    ("In the PivotTable: click Sum of Sales > Value Field Settings > Average", "The same numbers as this table"),
], reset="Reset: Sum in @F1", dv=[("@F1", _ag)],
    cf=[(f"@D{_a9}:@D{_b9}", f"=@D{_a9}=MAX(@$D${_a9}:@$D${_b9})", "good")])]


# ---------------------------------------------------------------- 2.10 PivotTables, part 2
_cats = ["(All)"] + _srt(_ts.Category); _pays = ["(All)"] + _srt(_ts.Payment)
_g2110 = [[SP("Filter: Category"), None, None, None, IN("Electronics", span=2)],
          [SP("Filter: Payment"), None, None, None, IN("(All)", span=2)],
          [None],
          [H("Row Labels", span=2), None, H("Sum of Sales", span=3)]]
_a10 = len(_g2110) + 1
_flt = '(tSales[Store]=@B{r})*((tSales[Category]=@$F$1)+(@$F$1="(All)")>0)*((tSales[Payment]=@$F$2)+(@$F$2="(All)")>0)'
for s in _stores:
    r = len(_g2110) + 1
    _g2110.append([C(s, span=2), None, OUT(f'=IF(SUMPRODUCT({_flt.format(r=r)}*tSales[Sales])=0,"(row hidden: no sales)",SUMPRODUCT({_flt.format(r=r)}*tSales[Sales]))', "#,##0", span=3)])
_b10 = len(_g2110)
_g2110 += [[None], [SP("Grand Total"), None, None, None,
                    OUT('=SUMPRODUCT(((tSales[Category]=@F1)+(@F1="(All)")>0)*((tSales[Payment]=@F2)+(@F2="(All)")>0)*tSales[Sales])', "#,##0", span=2)],
           [SP("Rows the PivotTable shows"), None, None, None, OUT(f"=COUNT(@D{_a10}:@D{_b10})", "int", ans=8)]]
def _f10(c=None, p=None):
    x = _ts if c is None else _ts[_ts.Category == c]
    x = x if p is None else x[x.Payment == p]
    g = x.groupby("Store").Sales.sum()
    return int(g.sum()), int((g > 0).sum()), [s for s in _stores if s not in g.index]
_e, _h, _hc = _f10("Electronics"), _f10("Home"), _f10("Home", "Card")
I["2.10.10"] = [LV("Report filter: one PivotTable, many views", _g2110, [
    ("Read the total", f"Electronics only: ₦{_e[0]:,}, as in the step above"),
    ("Change @F1 to Home", f"{', '.join(_h[2])} disappear: a PivotTable hides rows with nothing to show. {_h[1]} rows, ₦{_h[0]:,}"),
    ("Change @F2 to Card", f"Two filters at once: {_hc[1]} rows, ₦{_hc[0]:,}"),
    ("Set both back to (All)", f"All 8 stores, ₦{int(_ts.Sales.sum()):,}"),
    ("In the PivotTable: Category to Filters, choose Electronics", "The same view; the filter sits above the report"),
], reset="Reset: Electronics in @F1; (All) in @F2", dv=[("@F1", _cats), ("@F2", _pays)],
    cf=[(f"@D{_a10}:@D{_b10}", f'=ISTEXT(@D{_a10})', "pick")])]

_gp = ["Months", "Quarters", "Days", "Years"]
_dts = pd.to_datetime(_ts.OrderDate)
_key = ('CHOOSE(MATCH(@$F$1,' + _arr(_gp) + ',0),TEXT(tSales[OrderDate],"mm mmm"),"Qtr"&ROUNDUP(MONTH(tSales[OrderDate])/3,0),'
        'TEXT(tSales[OrderDate],"mm-dd ddd"),YEAR(tSales[OrderDate])&"")')
_mk = _dts.dt.strftime("%m %b")
_mo = _ts.Sales.groupby(_mk).sum()
_g2111 = [[SP("Group dates by"), None, None, None, IN("Months", span=2)],
          [SP("Rows in the PivotTable"), None, None, None, OUT(f"=ROWS(UNIQUE({_key}))", "int", dyn=True, ans=len(_mo))],
          [None],
          [H("Row Labels", span=2), None, H("Sum of Sales", span=2), None, H("Trend", span=3)]]
_a11 = len(_g2111) + 1
for k in range(1, 9):
    r = len(_g2111) + 1
    lab = list(_mo.index)[k - 1] if k <= len(_mo) else ""
    v = int(_mo[lab]) if lab else ""
    _g2111.append([OUT(f'=IFERROR(INDEX(SORT(UNIQUE({_key})),{k}),"")', span=2, dyn=True, ans=lab), None,
                   OUT(f'=IF(@B{r}="","",SUMPRODUCT(({_key}=@B{r})*tSales[Sales]))', "#,##0", span=2, dyn=True, ans=v), None,
                   OUT(f'=IF(@B{r}="","",REPT("█",ROUND(@D{r}/MAX(@$D${_a11}:@$D${_a11 + 7})*20,0)))', "bar", span=3, ans=("█" * round(v / _mo.max() * 20)) if lab else "")])
_g2111 += [[C("Only the first 8 rows are shown here", span=8)]]
I["2.10.11"] = [LV("Group 80 dates into months, quarters or years", _g2111, [
    ("Read the months", f"{len(_mo)} rows from 80 dates: January is the peak (₦{int(_mo.iloc[0]):,}), March the low"),
    ("Change @F1 to Quarters", f"2 rows: Qtr1 ₦{int(_ts.Sales[_dts.dt.quarter == 1].sum()):,} and Qtr2 ₦{int(_ts.Sales[_dts.dt.quarter == 2].sum()):,}"),
    ("Change @F1 to Days", f"{_dts.nunique()} rows: far too many to read. Grouping is what turns dates into a trend"),
    ("Change @F1 to Years", "1 row: useful only when the data spans several years"),
    ("In the PivotTable: OrderDate to Rows, right-click a date > Group > Months and Quarters", "Both levels at once"),
], reset="Reset: Months in @F1", dv=[("@F1", _gp)])]

_q = _ts.Qty
def _bands12(s, e, by):
    out, lo = [], s
    if (_q < s).any():
        out.append((f"<{s}", int((_q < s).sum())))
    while lo <= e:
        hi = lo + by - 1
        out.append((f"{lo}-{hi}", int(((_q >= lo) & (_q <= hi)).sum())))
        lo += by
    if (_q > e).any():
        out.append((f">{e}", int((_q > e).sum())))
    return out
_b12 = _bands12(1, 8, 2)
_g2112 = [[SP("Group Qty: Starting at"), None, None, None, IN(1, "int")],
          [SP("Ending at"), None, None, None, IN(8, "int")],
          [SP("By"), None, None, None, IN(2, "int")],
          [None],
          [H("Qty band", span=2), None, H("Orders")]]
_a12 = len(_g2112) + 1
_lo = "(@$F$1+(ROW()-ROW(@$B${a})-IF(COUNTIF(tSales[Qty],\"<\"&@$F$1)>0,1,0))*@$F$3)"
for k in range(1, 7):
    r = len(_g2112) + 1
    lo = f"(@$F$1+({k}-1-IF(COUNTIF(tSales[Qty],\"<\"&@$F$1)>0,1,0))*@$F$3)"
    lab = (f'=IF(AND({k}=1,COUNTIF(tSales[Qty],"<"&@$F$1)>0),"<"&@$F$1,IF({lo}<=@$F$2,{lo}&"-"&({lo}+@$F$3-1),'
           f'IF(AND({lo}-@$F$3<=@$F$2,COUNTIF(tSales[Qty],">"&(@$F$2+MOD(@$F$3-MOD(@$F$2-@$F$1+1,@$F$3),@$F$3)))>0),">"&(@$F$2+MOD(@$F$3-MOD(@$F$2-@$F$1+1,@$F$3),@$F$3)),"")))')
    cnt = (f'=IF(@B{r}="","",IF(LEFT(@B{r},1)="<",COUNTIF(tSales[Qty],"<"&@$F$1),IF(LEFT(@B{r},1)=">",COUNTIF(tSales[Qty],@B{r}),'
           f'COUNTIFS(tSales[Qty],">="&LEFT(@B{r},FIND("-",@B{r})-1),tSales[Qty],"<="&MID(@B{r},FIND("-",@B{r})+1,9)))))')
    _g2112.append([OUT(lab, span=2, ans=_b12[k - 1][0] if k <= len(_b12) else ""), None, OUT(cnt, "int", ans=_b12[k - 1][1] if k <= len(_b12) else "")])
_g2112 += [[None], [SP("Group Ikeja and Lekki as 'Lagos'?"), None, None, None, IN("No")],
           [H("Store", span=2), None, H("Group"), H("Sales", span=2)]]
_a12b = len(_g2112) + 1
for s in _stores:
    r = len(_g2112) + 1
    _g2112.append([C(s, span=2), None, OUT(f'=IF(AND(@$F${_a12b - 2}="Yes",OR(@B{r}="Ikeja",@B{r}="Lekki")),"Lagos",@B{r})'),
                   OUT(f"=SUMIFS(tSales[Sales],tSales[Store],@B{r})", "#,##0", span=2)])
_g2112 += [[SP("Lagos total"), None, None, None, OUT(f'=SUMIFS(@E{_a12b}:@E{_a12b + 7},@D{_a12b}:@D{_a12b + 7},"Lagos")', "#,##0", span=2)]]
_lag = int(_st["Ikeja"] + _st["Lekki"])
I["2.10.12"] = [LV("Group numbers into bands, and text into your own groups", _g2112, [
    ("Read the Qty bands", ", ".join(f"{a}: {b}" for a, b in _b12) + ": most orders are 1–2 items"),
    ("Change @F3 to 4", ", ".join(f"{a}: {b}" for a, b in _bands12(1, 8, 4)) + ": wider bands, fewer rows"),
    ("Back to 2. Change @F1 to 2", ", ".join(f"{a}: {b}" for a, b in _bands12(2, 8, 2)) + ": values below the start collect in <2"),
    (f"Set @F{_a12b - 2} to Yes", f"Ikeja and Lekki become Lagos: ₦{_lag:,}, without touching the data"),
    ("In the PivotTable: select Ikeja and Lekki > right-click > Group, rename Group1 to Lagos", "The same total"),
], reset=f"Reset: 1, 8, 2 in @F1:@F3; No in @F{_a12b - 2}",
    dv=[("@F3", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": 8}), (f"@F{_a12b - 2}", ["No", "Yes"])],
    cf=[(f"@D{_a12b}:@D{_a12b + 7}", f'=@D{_a12b}="Lagos"', "pick")])]

d = B("2.10.13")
_bad = [b for b, v in zip(d.BookingID, d.Revenue) if not isinstance(v, (int, float)) or v is None or v != v]
_tot13 = int(sum(v for v in d.Revenue if isinstance(v, (int, float)) and v == v))
_nn = int(sum(1 for v in d.Revenue if v is not None and not (isinstance(v, float) and v != v)))
I["2.10.13"] = [LV("Why does it say Count? Find and fix the cells that cause it", [
    [SP("Cells in the Revenue column"), None, None, None, OUT("=ROWS({Revenue:})", "int")],
    [SP("…holding real numbers"), None, None, None, OUT("=COUNT({Revenue:})", "int")],
    [SP("…blank or text"), None, None, None, OUT("=@F1-@F2", "int")],
    [None],
    [SP("The PivotTable will default to"), None, None, None, OUT('=IF(@F3>0,"Count of Revenue","Sum of Revenue")', span=2)],
    [SP("…and show"), None, None, None, OUT("=IF(@F3>0,COUNTA({Revenue:}),SUM({Revenue:}))", "#,##0", span=2)],
    [SP("The true total"), None, None, None, OUT("=SUM({Revenue:})", "#,##0", span=2)],
    [SP("Cells to fix"), None, None, None, OUT('=TEXTJOIN(", ",TRUE,IF(ISNUMBER({Revenue:}),"",{BookingID:}))', span=4, dyn=True, ans=", ".join(_bad))],
    [SP("Verdict"), None, None, None, OUT('=IF(@F3>0,"✘ a count of "&@F6&" could be read as money","✔ every cell is a number: Sum is the default")', span=4)],
], [
    ("Read @F5:@F7", f"Count of Revenue = {_nn}, while the true total is ₦{_tot13:,}"),
    ("Read @F8", f"{', '.join(_bad)}: two blanks and one n/a"),
    ("Type 0 in the Revenue cells of those three bookings in the table above", "@F3 drops to 0; the default flips to Sum of Revenue"),
    ("Refresh the PivotTable and remove and re-add Revenue", f"Sum of Revenue = ₦{_tot13:,} by default"),
    ("Ask: is 0 right for a blank?", "Only if the guest truly paid nothing. Otherwise find the real figure; never guess"),
], reset=f"Reset: clear the Revenue cells of {_bad[0]} and {_bad[2]}; type n/a for {_bad[1]}",
    cf=[("@F9", '=LEFT(@F9,1)="✔"', "good"), ("@F9", '=LEFT(@F9,1)="✘"', "bad"), ("{Revenue:}", '=NOT(ISNUMBER({Revenue@1}))', "bad")])]

_sva = ["No Calculation", "% of Grand Total", "Difference From", "% Difference From", "Rank Largest to Smallest", "Running Total In"]
_g2114 = [[SP("Show Values As"), None, None, None, IN("% of Grand Total", span=3)],
          [SP("Base item (for Difference From)"), None, None, None, IN("Lekki", span=2)],
          [None],
          [H("Store", span=2), None, H("Sum of Sales", span=2), None, H("Shown as", span=3)]]
_a14 = len(_g2114) + 1
_b14 = _a14 + len(_stores) - 1
_tot = int(_ts.Sales.sum())
for k, s in enumerate(_stores):
    r = len(_g2114) + 1
    v = f"@D{r}"; base = f"SUMIFS(@$D${_a14}:@$D${_b14},@$B${_a14}:@$B${_b14},@$F$2)"
    f = (f'=CHOOSE(MATCH(@$F$1,{_arr(_sva)},0),TEXT({v},"#,##0"),TEXT({v}/SUM(@$D${_a14}:@$D${_b14}),"0.0%"),'
         f'IF(@B{r}=@$F$2,"(base)",TEXT({v}-{base},"+#,##0;-#,##0")),IF(@B{r}=@$F$2,"(base)",TEXT({v}/{base}-1,"+0.0%;-0.0%")),'
         f'RANK({v},@$D${_a14}:@$D${_b14}),TEXT(SUM(@$D${_a14}:@D{r}),"#,##0"))')
    _g2114.append([C(s, span=2), None, OUT(f"=SUMIFS(tSales[Sales],tSales[Store],@B{r})", "#,##0", span=2), None,
                   OUT(f, span=3, ans=f"{int(_st[s]) / _tot:.1%}")])
_rk = _st.rank(ascending=False).astype(int)
I["2.10.14"] = [LV("Show Values As: the same numbers, six ways", _g2114, [
    ("Read Shown as", ", ".join(f"{s} {int(_st[s]) / _tot:.1%}" for s in _stores[:3]) + " …: shares of the total, matching the step above"),
    ("Change @F1 to Difference From (base Lekki)", f"Every store is behind Lekki; Garki by ₦{int(_st['Lekki'] - _st['Garki']):,}"),
    ("Change @F1 to % Difference From", f"Garki is {int(_st['Garki']) / int(_st['Lekki']) - 1:+.1%} against Lekki"),
    ("Change @F2 to Ogui", "Now Bodija and Lekki are ahead (+), the rest behind: the base decides the story"),
    ("Change @F1 to Rank, then Running Total In", f"Lekki 1, Bodija 2, Ogui 3; the running total ends at ₦{_tot:,}"),
], reset="Reset: % of Grand Total in @F1; Lekki in @F2", dv=[("@F1", _sva), ("@F2", _stores)],
    cf=[(f"@F{_a14}:@F{_b14}", f'=LEFT(@F{_a14},1)="-"', "bad"), (f"@F{_a14}:@F{_b14}", f'=LEFT(@F{_a14},1)="+"', "good"),
        (f"@B{_a14}:@F{_b14}", f"=@$B{_a14}=@$F$2", "blue")])]

_how = ["Value Field Settings > Number Format", "Home > Format Cells on the cells"]
_g2115 = [[SP("How the format was applied"), None, None, None, IN(_how[0], span=4)],
          [SP("Format code"), None, None, None, IN("₦#,##0", text=True, span=2)],
          [SP("Then the layout changes or the data is refreshed?"), None, None, None, IN("No")],
          [None],
          [H("Store", span=2), None, H("Value"), H("Displayed", span=3)]]
_a15 = len(_g2115) + 1
for s in _stores:
    r = len(_g2115) + 1
    _g2115.append([C(s, span=2), None, OUT(f"=SUMIFS(tSales[Sales],tSales[Store],@B{r})", "int"),
                   OUT(f'=IF(AND(@$F$1="{_how[1]}",@$F$3="Yes"),TEXT(@D{r},"0"),TEXT(@D{r},@$F$2))', span=3, ans=f"₦{int(_st[s]):,}")])
_b15 = len(_g2115)
_g2115 += [[None], [SP("Verdict"), None, None, None,
                    OUT(f'=IF(@F1="{_how[0]}","✔ the field owns the format: it survives","✘ at risk: cell formats can vanish when the PivotTable changes")', span=4, wrap=True)]]
I["2.10.15"] = [LV("Format designer: and does the format survive?", _g2115, [
    ("Read Displayed", f"₦{int(_st['Bodija']):,} etc.: the format code from @F2"),
    ('Type ₦#,##0.0,,"m" in @F2', f"₦{int(_st['Bodija']) / 1e6:.1f}m: two commas divide by a million. Short and readable"),
    ("Change @F1 to Home > Format Cells, then @F3 to Yes", "The display falls back to bare numbers: formatting the cells is not attached to the field"),
    ("Back to Value Field Settings", "✔ survives: the format belongs to Sum of Sales, wherever it moves"),
], reset=f"Reset: {_how[0]} in @F1; ₦#,##0 in @F2; No in @F3", dv=[("@F1", _how), ("@F3", ["No", "Yes"])],
    cf=[(f"@F{_b15 + 2}", f'=LEFT(@F{_b15 + 2},1)="✔"', "good"), (f"@F{_b15 + 2}", f'=LEFT(@F{_b15 + 2},1)="✘"', "bad")])]

_so = ["Largest to Smallest", "Smallest to Largest", "A to Z"]
_by = ["Sum of Sales", "Count of orders"]
_val = 'IF(@$F$3="Sum of Sales",SUMIFS(tSales[Sales],tSales[Store],{s}),COUNTIFS(tSales[Store],{s}))'
_g2116 = [[SP("Sort"), None, None, None, IN("Largest to Smallest", span=2)],
          [SP("Top N filter (blank = all)"), None, None, None, IN(3, "int")],
          [SP("By"), None, None, None, IN("Sum of Sales", span=2)],
          [None],
          [H("#"), H("Store", span=2), None, H("Value", span=2), None, H("Shown?", span=2)]]
_a16 = len(_g2116) + 1
_ord = sorted(_stores, key=lambda s: -_st[s])
for k in range(1, 9):
    r = len(_g2116) + 1
    _g2116.append([C(k), OUT("=" + f'INDEX(SORTBY(UNIQUE(tSales[Store]),IF(@$F$1="A to Z",ROW(UNIQUE(tSales[Store]))*0,{_val.format(s="UNIQUE(tSales[Store])")}),IF(@$F$1="Smallest to Largest",1,-1),UNIQUE(tSales[Store]),1),{k})',
                                    span=2, dyn=True, ans=_ord[k - 1]), None,
                   OUT("=" + _val.format(s=f"@C{r}"), "#,##0", span=2, ans=int(_st[_ord[k - 1]])), None,
                   OUT(f'=IF(@F$2="","✔",IF(@E{r}>=LARGE(@$E${_a16}:@$E${_a16 + 7},MIN(@$F$2,8)),"✔","hidden"))', span=2, ans="✔" if k <= 3 else "hidden")])
_b16 = len(_g2116)
_g2116 += [[None], [SP("Rows shown"), None, None, None, OUT(f'=COUNTIF(@G{_a16}:@G{_b16},"✔")', "int", ans=3)],
           [SP("Share of total sales they cover"), None, None, None, OUT(f'=SUMIFS(@E{_a16}:@E{_b16},@G{_a16}:@G{_b16},"✔")/SUM(@E{_a16}:@E{_b16})', "pct", ans=sum(_st[s] for s in _ord[:3]) / _tot)]]
_cn = _ts.Store.value_counts()
_t4 = int((_cn >= sorted(_cn, reverse=True)[3]).sum())
I["2.10.16"] = [LV("Sort and Top N: the manager's shortlist", _g2116, [
    ("Read the list", f"{', '.join(_ord[:3])} first; Top 3 covers {sum(_st[s] for s in _ord[:3]) / _tot:.0%} of all sales"),
    ("Change @F2 to 5, then clear it", "More of the list shows; blank shows every store"),
    ("Set @F2 to 4 and @F3 to Count of orders", f"{_t4} rows for a Top 4: Bodija and Wuse tie on 10 orders, and a tie keeps both in"),
    ("Change @F1 to A to Z", "Alphabetical, but the Top N filter still chooses by value"),
    ("In the PivotTable: Row Labels drop-down > Value Filters > Top 10 > Top 3", "The same shortlist"),
], reset="Reset: Largest to Smallest in @F1; 3 in @F2; Sum of Sales in @F3", dv=[("@F1", _so), ("@F3", _by)],
    cf=[(f"@G{_a16}:@G{_b16}", f'=@G{_a16}="hidden"', "bad"), (f"@G{_a16}:@G{_b16}", f'=@G{_a16}="✔"', "good")])]

d = B("2.10.17")
_avg = d.groupby("State", sort=False).PricePerLitre.mean()
_sts = list(_avg.index)
_g2117 = [[H("State", span=2), None, H("PivotTable (last refreshed)", span=2), None, H("Live data now", span=2), None, H("Up to date?")]]
for s in _sts:
    r = len(_g2117) + 1
    _g2117.append([C(s, span=2), None, TY(round(float(_avg[s]), 2), "#,##0.0", span=2), None,
                   OUT(f"=AVERAGEIFS({{PricePerLitre:}},{{State:}},@B{r})", "#,##0.0", span=2), None, OUT(f'=IF(ROUND(@D{r},1)=ROUND(@F{r},1),"✔","✘ stale")')])
r = len(_g2117) + 1
_g2117.append([C("Grand Total", span=2), None, TY(round(float(d.PricePerLitre.mean()), 2), "#,##0.0", span=2), None,
               OUT("=AVERAGE({PricePerLitre:})", "#,##0.0", span=2), None, OUT(f'=IF(ROUND(@D{r},1)=ROUND(@F{r},1),"✔","✘ stale")')])
_nb = len(_g2117)
_g2117 += [[None], [SP("Verdict"), None, None, None, OUT(f'=IF(COUNTIF(@H2:@H{_nb},"✔")={_nb - 1},"✔ safe to report","✘ Refresh before you report: Alt+F5")', span=4)]]
_new17 = (d.PricePerLitre.sum() - d.PricePerLitre[0] + 1100) / len(d)
I["2.10.17"] = [LV("Stale or fresh? The PivotTable keeps its old numbers", _g2117, [
    ("Read the table", f"The typed column is what the PivotTable showed when it was built: Grand Total {d.PricePerLitre.mean():,.1f}. All ✔"),
    ("Change Lagos Jan in the data above (cell {PricePerLitre@1}) to 1100", f"Live data jumps to {_new17:,.1f}; the PivotTable column does not move: ✘ stale"),
    ("In the real PivotTable: right-click > Refresh (Alt+F5)", f"It now says {_new17:,.1f}, like the live column"),
    ("PivotTable Options > Data > Refresh data when opening the file", "A safety net, but still refresh before you report"),
], reset="Reset: type 961 in {PricePerLitre@1}, then refresh the PivotTable",
    cf=[(f"@H2:@H{_nb}", '=@H2="✔"', "good"), (f"@H2:@H{_nb}", '=LEFT(@H2,1)="✘"', "bad"),
        (f"@F{_nb + 2}", f'=LEFT(@F{_nb + 2},1)="✔"', "good"), (f"@F{_nb + 2}", f'=LEFT(@F{_nb + 2},1)="✘"', "bad")])]

_zones = _srt(_ts.Zone)
_zof = dict(zip(_ts.Store, _ts.Zone))
_mn = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
_g2118 = [[H("Slicer: Zone (Yes = button pressed)", span=8)]]
_zr = {}
for z in _zones:
    r = len(_g2118) + 1
    _zr[z] = r
    _g2118.append([C(z, span=3), None, None, IN("Yes")])
_g2118 += [[None], [H("Timeline: OrderDate", span=8)],
           [SP("From month"), None, None, None, IN("Jan")], [SP("To month"), None, None, None, IN("Jun")]]
_m1, _m2 = len(_g2118) - 1, len(_g2118)
_g2118 += [[None], [H("Store", span=2), None, H("Zone", span=2), None, H("Sum of Sales", span=2)]]
_a18 = len(_g2118) + 1
_win = f'tSales[OrderDate],">="&DATE(2025,MATCH(@$F${_m1},{_arr(_mn)},0),1),tSales[OrderDate],"<="&EOMONTH(DATE(2025,MATCH(@$F${_m2},{_arr(_mn)},0),1),0)'
for s in _stores:
    r = len(_g2118) + 1
    z = _zof[s]
    _g2118.append([C(s, span=2), None, C(z, span=2), None,
                   OUT(f'=IF(@$E${_zr[z]}<>"Yes","",IF(SUMIFS(tSales[Sales],tSales[Store],@B{r},{_win})=0,"",SUMIFS(tSales[Sales],tSales[Store],@B{r},{_win})))', "#,##0", span=2,
                       ans=int(_st[s]))])
_b18 = len(_g2118)
_g2118 += [[None], [SP("Grand Total"), None, None, None, OUT(f"=SUM(@F{_a18}:@F{_b18})", "#,##0", span=2, ans=_tot)],
           [SP("Zones selected"), None, None, None, OUT(f'=COUNTIF(@E2:@E{len(_zones) + 1},"Yes")&" of {len(_zones)}"')]]
_mar = int(_ts.Sales[_dts.dt.month == 3].sum())
I["2.10.18"] = [LV("Slicer buttons and a timeline", _g2118, [
    ("Read the Grand Total", f"All zones, January to June: ₦{_tot:,}"),
    ("Set every zone to No except South-West", f"Only Bodija, Ikeja and Lekki remain: ₦{int(_zt['South-West']):,}, as in the step above"),
    (f"Set all zones back to Yes. Set @F{_m1} and @F{_m2} to Mar", f"March only: ₦{_mar:,}. That is what the Timeline does"),
    ("Ask: who benefits from slicers?", "People who never open the Field List: they click buttons"),
    ("In the PivotTable: PivotTable Analyze > Insert Slicer > Zone, then Insert Timeline > OrderDate", "The real buttons and timeline"),
], reset=f"Reset: Yes in every zone; Jan in @F{_m1}; Jun in @F{_m2}",
    dv=[(f"@E2:@E{len(_zones) + 1}", ["Yes", "No"]), (f"@F{_m1}", _mn), (f"@F{_m2}", _mn)],
    cf=[(f"@B2:@E{len(_zones) + 1}", "=@$E2=\"Yes\"", "good")])]


# ============================================================================================================== 2.11
_hb = B("2.11.2")                                    # tBookingsPC, 50 Atlantic Pearl bookings
_rooms, _chans, _stat = _srt(_hb.RoomType), _srt(_hb.Channel), _srt(_hb.Status)
_flds = ["RoomType", "Channel", "Status"]
_items = {"RoomType": _rooms, "Channel": _chans, "Status": _stat}
_meas = ["Revenue", "Nights", "Bookings"]


def _mcol(cell):
    """The value column for the chosen measure (Bookings = a 1 per row)."""
    return f'CHOOSE(MATCH({cell},{_arr(_meas)},0),tBookingsPC[Revenue],tBookingsPC[Nights],tBookingsPC[Nights]^0)'


def _fcol(cell, extra=0):
    """The column of the chosen field; extra=1 adds a '(none)' option at the end."""
    cols = [f"tBookingsPC[{f}]" for f in _flds] + (["tBookingsPC[RoomType]"] if extra else [])
    return f'CHOOSE(MATCH({cell},{_arr(_flds + (["(none)"] if extra else []))},0),' + ",".join(cols) + ")"


def _lab(cell, k, fields=_flds):
    """k-th item of the chosen field, as literals (blank when that field has fewer items)."""
    return f'CHOOSE(MATCH({cell},{_arr(fields)},0),' + ",".join(_x(_items[f][k - 1]) if k <= len(_items[f]) else '""' for f in fields) + ")"


def _agg(df, by, m):
    g = df.groupby(by)
    return (g.Revenue.sum() if m == "Revenue" else g.Nights.sum() if m == "Nights" else g.size()).astype(int)


def _top(s):
    return s.idxmax(), int(s.max())


_CHK = lambda rng: [(rng, f'=LEFT(@{rng.split(":")[0][1:]},1)="✔"', "good"), (rng, f'=LEFT(@{rng.split(":")[0][1:]},1)="✘"', "bad")]

# ---------------------------------------------------------------- 2.11.1 the chart follows its table
_g2111b = [[SP("Axis field (PivotTable Rows)"), None, None, None, IN("RoomType", span=2)],
           [SP("Values"), None, None, None, IN("Revenue", span=2)],
           [SP("Class guess: the tallest column"), None, None, None, IN(None, span=2)],
           [SP("Chart title (live)"), None, None, None, OUT('=IF(@F2="Bookings","Number of bookings","Sum of "&@F2)&" by "&@F1', span=6, ans="Sum of Revenue by RoomType")],
           [None],
           [H("Axis item", span=2), None, H("Value", span=2), None, H("Share")]]
_a1 = len(_g2111b) + 1
_rv = _agg(_hb, "RoomType", "Revenue")
for k in range(1, 5):
    r = len(_g2111b) + 1
    _g2111b.append([OUT("=" + _lab("@$F$1", k), span=2, ans=_rooms[k - 1]), None,
                    OUT(f'=IF(@B{r}="","",SUMPRODUCT(({_fcol("@$F$1")}=@B{r})*{_mcol("@$F$2")}))', "#,##0", span=2, ans=int(_rv.iloc[k - 1])), None,
                    OUT(f'=IF(@B{r}="","",@D{r}/SUM(@$D${_a1}:@$D${_a1 + 3}))', "pct0", ans=float(_rv.iloc[k - 1] / _rv.sum()))])
_b1 = len(_g2111b)
_t1 = _top(_rv)
_g2111b += [[None],
            [SP("Tallest column"), None, None, None, OUT(f"=INDEX(@B{_a1}:@B{_b1},MATCH(MAX(@D{_a1}:@D{_b1}),@D{_a1}:@D{_b1},0))", span=2, ans=_t1[0])],
            [SP("Guess check"), None, None, None, CHK(f'=IF(@F3="","",IF(@F3=@F{_b1 + 2},"✔ right","✘ it is "&@F{_b1 + 2}))')]]
_bk = _agg(_hb, "RoomType", "Bookings")
_ch1 = _agg(_hb, "Channel", "Bookings")
_st1 = _agg(_hb, "Status", "Revenue")
I["2.11.1"] = [LV("The chart follows its table: change the table, the chart redraws", _g2111b, [
    ("Ask: 'Which room type earns the most?' Type the class's guess in @F3", f"{_t1[0]}: ₦{_t1[1]:,} ({_t1[1] / _rv.sum():.0%}); the check says ✔ or names it"),
    ("Change @F2 to Bookings", f"The chart redraws by itself: {_top(_bk)[0]} is now tallest ({_top(_bk)[1]} bookings). Nobody re-selected any cells"),
    ("Change @F1 to Channel", f"New columns, same chart: {_top(_ch1)[0]} leads with {_top(_ch1)[1]} of 50 bookings"),
    ("Change @F1 to Status and @F2 to Revenue", f"Only Stayed has a visible column (₦{int(_st1['Stayed']):,}): Cancelled and No-show bookings earn ₦0, so their columns are flat"),
    ("Say: 'A PivotChart works like this, but the table is a PivotTable'", "Drag a field in the Field List and both the PivotTable and the chart change; 2.11.2 builds the real one"),
], reset=f"Reset: RoomType in @F1; Revenue in @F2; clear @F3", dv=[("@F1", _flds), ("@F2", _meas), ("@F3", {"validate": "list", "source": f"=@$B${_a1}:@$B${_b1}"})],
    cf=[(f"@B{_a1}:@F{_b1}", f"=AND(@$D{_a1}<>\"\",@$D{_a1}=MAX(@$D${_a1}:@$D${_b1}))", "pick")] + _CHK(f"@F{_b1 + 3}"),
    chart=dict(type="column", cats=f"@B{_a1}:@B{_b1}", vals=[f"@D{_a1}:@D{_b1}"], title_ref="@F4", labels=True, y_fmt="#,##0", height=260))]

# ---------------------------------------------------------------- 2.11.2 one chart, five views
_chf = '((tBookingsPC[Channel]=@$F$1)+(@$F$1="(All)")>0)'
_g2112 = [[SP("Channel button on the chart (filter)"), None, None, None, IN("(All)", span=2)],
          [SP("Chart title (live)"), None, None, None, OUT('="Revenue by room type: "&IF(@F1="(All)","all channels",@F1&" only")', span=6, ans="Revenue by room type: all channels")],
          [None],
          [H("RoomType", span=2), None, H("Sum of Revenue", span=2), None, H("Bookings")]]
_a2 = len(_g2112) + 1
for k, rm in enumerate(_rooms):
    r = len(_g2112) + 1
    _g2112.append([C(rm, span=2), None, OUT(f"=SUMPRODUCT((tBookingsPC[RoomType]=@B{r})*{_chf}*tBookingsPC[Revenue])", "#,##0", span=2, ans=int(_rv[rm])), None,
                   OUT(f"=SUMPRODUCT((tBookingsPC[RoomType]=@B{r})*{_chf})", "int", ans=int(_bk[rm]))])
_b2 = len(_g2112)
_g2112 += [[L("Grand Total", span=2), None, OUT(f"=SUM(@D{_a2}:@D{_b2})", "#,##0", span=2, ans=int(_rv.sum())), None, OUT(f"=SUM(@F{_a2}:@F{_b2})", "int", ans=50)],
           [None],
           [SP("Top room type in this view"), None, None, None, OUT(f"=INDEX(@B{_a2}:@B{_b2},MATCH(MAX(@D{_a2}:@D{_b2}),@D{_a2}:@D{_b2},0))", span=2, ans=_t1[0])]]
_byc = {c: _agg(_hb[_hb.Channel == c], "RoomType", "Revenue").reindex(_rooms, fill_value=0) for c in _chans}
_srtc = {c: v.sort_values(ascending=False) for c, v in _byc.items()}
_oc, _wc, _cc = _srtc["OTA"], _srtc["Walk-in"], _srtc["Corporate"]
I["2.11.2"] = [LV("One chart, five views: the Channel button", _g2112, [
    ("Read the chart (all channels)", f"{_t1[0]} leads with ₦{_t1[1]:,}"),
    ("Change @F1 to OTA", f"The chart redraws: {_oc.index[0]} leads (₦{int(_oc.iloc[0]):,}), {_oc.index[1]} second (₦{int(_oc.iloc[1]):,})"),
    ("Change @F1 to Walk-in", f"{_wc.index[0]} leads (₦{int(_wc.iloc[0]):,}): the answer depends on the channel"),
    ("Change @F1 to Corporate", f"{_cc.index[0]} ₦{int(_cc.iloc[0]):,} against {_cc.index[1]} ₦{int(_cc.iloc[1]):,}: only ₦{int(_cc.iloc[0] - _cc.iloc[1]):,} apart. Without data labels nobody could tell"),
    ("Ask: 'Without a PivotChart, how many charts would this take?'", "Five (all channels plus one per channel), or re-selecting cells five times. A PivotChart is one chart with a button"),
    ("In the real PivotChart from the step above: drag Channel to Filters, then use the Channel button on the chart", "The same five views"),
], reset="Reset: (All) in @F1", dv=[("@F1", ["(All)"] + _chans)],
    cf=[(f"@B{_a2}:@F{_b2}", f"=@$D{_a2}=MAX(@$D${_a2}:@$D${_b2})", "pick")],
    chart=dict(type="column", cats=f"@B{_a2}:@B{_b2}", vals=[f"@D{_a2}:@D{_b2}"], title_ref="@F2", labels=True, y_fmt="#,##0", height=260))]

# ---------------------------------------------------------------- 2.11.3 normal chart vs PivotChart
_srt3 = B("2.11.3")
_g2113 = [[SP("Filter: Channel"), None, None, None, IN("(All)", span=2)],
          [None],
          [H("RoomType", span=2), None, H("Normal chart (typed)", span=2), None, H("PivotChart (live)", span=2), None, H("Same?")]]
_a3 = len(_g2113) + 1
for rm, v in zip(_srt3.RoomType, _srt3.Revenue):
    r = len(_g2113) + 1
    _g2113.append([C(rm, span=2), None, TY(int(v), "#,##0", span=2), None,
                   OUT(f"=SUMPRODUCT((tBookingsPC[RoomType]=@B{r})*{_chf}*tBookingsPC[Revenue])", "#,##0", span=2, ans=int(_rv[rm])), None,
                   CHK(f'=IF(@D{r}=@F{r},"✔","✘ out of date")')])
_b3 = len(_g2113)
_g2113 += [[None], [SP("Rows where the normal chart is wrong"), None, None, None, OUT(f'=COUNTIF(@H{_a3}:@H{_b3},"✘*")&" of {_b3 - _a3 + 1}"', ans=f"0 of {_b3 - _a3 + 1}")]]
_dr = _byc["Direct"]
_p32 = _hb[_hb.BookingID == "AP-5032"].iloc[0]
I["2.11.3"] = [LV("Normal chart vs PivotChart: which one keeps up?", _g2113, [
    ("Read the table and the chart", "Both columns match: the two bars of each room type are the same height"),
    ("Change @F1 to Direct", f"The PivotChart bars drop (Executive ₦{int(_dr['Executive']):,}); the normal chart's bars stay put: {len(_rooms)} of {len(_rooms)} out of date"),
    ("Set @F1 back to (All). In tBookingsPC (topic 2.11.2) change AP-5032's Revenue from " + f"{int(_p32.Revenue):,} to {int(_p32.Revenue) + 100000:,}",
     f"{_p32.RoomType} jumps to ₦{int(_rv[_p32.RoomType]) + 100000:,} in the live column only: 1 of {len(_rooms)} out of date"),
    ("Say: 'In Excel the PivotChart updates when you Refresh (Alt+F5)'", "The normal chart never updates by itself: its cells were typed from an old report"),
    ("Change AP-5032 back to " + f"{int(_p32.Revenue):,}", "Both columns agree again"),
], reset=f"Reset: (All) in @F1; AP-5032's Revenue back to {int(_p32.Revenue):,}", dv=[("@F1", ["(All)"] + _chans)],
    cf=_CHK(f"@H{_a3}:@H{_b3}"),
    chart=dict(type="column", cats=f"@B{_a3}:@B{_b3}", vals=[f"@D{_a3}:@D{_b3}", f"@F{_a3}:@F{_b3}"], names=[f"@D{_a3 - 1}", f"@F{_a3 - 1}"],
               colors=["#B0B0B0", "#1B7F79"], title="Grey = normal chart (fixed cells), teal = PivotChart (follows the data)", y_fmt="#,##0", legend=True, height=260))]

# ---------------------------------------------------------------- 2.11.4 put the creation steps in order
_steps4 = ["Click any cell in tBookingsPC", "Insert > PivotChart > PivotChart", "Choose New Worksheet > OK",
           "Drag Channel to Axis (Categories)", "Drag Revenue to Values"]
_shown4 = [3, 1, 4, 0, 2]                                 # display order (indexes into _steps4)
_g2114 = [[H("Step (scrambled)", span=5), None, None, None, None, H("Order"), H("Check")]]
for i, j in enumerate(_shown4, 2):
    _g2114.append([C(_steps4[j], span=5), None, None, None, None, IN(None, "int"), CHK(f'=IF(@G{i}="","",IF(@G{i}={j + 1},"✔","✘"))')])
_n4 = len(_shown4) + 1
_ok4 = f'COUNTIF(@$H$2:@$H${_n4},"✔")={len(_shown4)}'
_rc4 = _agg(_hb, "Channel", "Revenue")
_g2114 += [[None], [SP("Steps in the right place"), None, None, None, OUT(f'=COUNTIF(@H2:@H{_n4},"✔")&" / {len(_shown4)}"', ans=f"0 / {len(_shown4)}")],
           [None], [H("Row Labels", span=2), None, H("Sum of Revenue", span=2)]]
_a4 = len(_g2114) + 1
for c in _chans:
    _g2114.append([OUT(f'=IF({_ok4},"{c}","?")', span=2, ans="?"), None,
                   OUT(f'=IF({_ok4},SUMIFS(tBookingsPC[Revenue],tBookingsPC[Channel],"{c}"),"?")', "#,##0", span=2, ans="?")])
_b4 = len(_g2114)
_t4c = _top(_rc4)
I["2.11.4"] = [LV("Put the five creation steps in order: the chart appears when they are right", _g2114, [
    ("Read the five steps. The class calls out the order; type 1 to 5 in column G", "A ✔ or ✘ per step"),
    ("Fix any ✘ until the score is 5 / 5", f"The PivotTable and its chart appear: {_t4c[0]} brings the most revenue (₦{_t4c[1]:,})"),
    ("Ask: 'Why click inside the table first?'", "Excel then picks the whole table as the source, including rows added later"),
    ("Clear one answer", "Everything turns back to ?: no PivotTable, no chart"),
    ("Do it for real on tBookingsPC (topic 2.11.2)", "The same four columns and the same numbers"),
], reset=f"Reset: select @G2:@G{_n4} and press Delete", dv=[(f"@G2:@G{_n4}", {"validate": "integer", "criteria": "between", "minimum": 1, "maximum": len(_shown4)})],
    cf=_CHK(f"@H2:@H{_n4}"),
    chart=dict(type="column", cats=f"@B{_a4}:@B{_b4}", vals=[f"@D{_a4}:@D{_b4}"], title="Your PivotChart: revenue by channel", labels=True, y_fmt="#,##0", height=240))]

# ---------------------------------------------------------------- 2.11.5 interface: where is it?
_where = ["On the chart", "On the ribbon", "In the Field List"]
_parts5 = [("Grey field buttons (RoomType ▼, Sum of Revenue)", "On the chart", "Filter or sort straight from the chart"),
           ("PivotChart Analyze tab", "On the ribbon", "Field Buttons, Refresh, Change Data Source, Insert Slicer"),
           ("Change Chart Type", "On the ribbon", "Design tab: switch to bar, line or pie"),
           ("Axis (Categories) box", "In the Field List", "The labels along the bottom: the PivotTable's Rows"),
           ("Legend (Series) box", "In the Field List", "One colour per item: the PivotTable's Columns"),
           ("Chart Elements (+) button", "On the chart", "Title, data labels and legend on or off")]
_g2115 = [[H("Part", span=4), None, None, None, H("Where is it?", span=2), None, H("Check"), H("What it does", span=5)]]
for i, (p, w, d) in enumerate(_parts5, 2):
    _g2115.append([C(p, span=4), None, None, None, IN(None, span=2), None, CHK(tick(f"@F{i}", w).replace("✘ think again", f"✘ {w}")),
                   OUT(f'=IF(@F{i}="","",{_x(d)})', span=5, ans="")])
_n5 = len(_parts5) + 1
_g2115 += [[None], [SP("Class score"), None, None, None, OUT(f'=COUNTIF(@H2:@H{_n5},"✔*")&" / {len(_parts5)}"', ans=f"0 / {len(_parts5)}")]]
I["2.11.5"] = [LV("Where is it? Find the parts of the PivotChart screen", _g2115, [
    ("Read each part. The class says where it lives; pick it in column F", "A tick or the right place, and column I explains what the part does"),
    ("Click a real PivotChart and point at each part as it is answered", "The PivotChart Analyze and Design tabs appear only while the chart is selected"),
    ("Click a cell away from the chart", "The tabs and the Field List disappear: the most common 'where did it go?' moment"),
    ("PivotChart Analyze > Field Buttons > Hide All", "The grey buttons go: tidy for a report, but the filter still works from the PivotTable"),
], reset=f"Reset: select @F2:@F{_n5} and press Delete", dv=[(f"@F2:@F{_n5}", _where)], cf=_CHK(f"@H2:@H{_n5}"))]

# ---------------------------------------------------------------- 2.11.6 Axis = Rows, Legend = Columns
_leg = _flds + ["(none)"]
_g2116b = [[SP("Axis (Categories) = PivotTable Rows"), None, None, None, IN("RoomType", span=2)],
           [SP("Legend (Series) = PivotTable Columns"), None, None, None, IN("Channel", span=2)],
           [SP("Values"), None, None, None, IN("Revenue", span=2)],
           [SP("Check"), None, None, None, CHK('=IF(@F1=@F2,"✘ pick two different fields","✔ "&@F1&" down the side, "&IF(@F2="(none)","one series",@F2&" across the top"))')],
           [None]]
_h6 = len(_g2116b) + 1
_hdr6 = [OUT('=@F1&" / "&@F2', span=2, ans="RoomType / Channel"), None]
for k, col in enumerate("DEFG", 1):
    _hdr6.append(OUT(f'=IF(@$F$2="(none)",{_x("Total") if k == 1 else chr(34) * 2},' + _lab("@$F$2", k) + ")", ans=_chans[k - 1]))
_hdr6.append(H("Grand Total"))
_g2116b.append(_hdr6)
_rc6 = _hb.pivot_table(index="RoomType", columns="Channel", values="Revenue", aggfunc="sum").reindex(index=_rooms, columns=_chans).fillna(0)
_lf = _fcol("@$F$2", 1)
for k in range(1, 5):
    r = len(_g2116b) + 1
    row = [OUT("=" + _lab("@$F$1", k), span=2, ans=_rooms[k - 1]), None]
    for j, col in enumerate("DEFG"):
        row.append(OUT(f'=IF(OR(@$B{r}="",@{col}${_h6}=""),"",SUMPRODUCT(({_fcol("@$F$1")}=@$B{r})*(({_lf}=@{col}${_h6})+(@$F$2="(none)")>0)*{_mcol("@$F$3")}))',
                       "#,##0", ans=int(_rc6.iloc[k - 1, j])))
    row.append(OUT(f'=IF(@B{r}="","",SUM(@D{r}:@G{r}))', "#,##0", ans=int(_rc6.iloc[k - 1].sum())))
    _g2116b.append(row)
_b6 = len(_g2116b)
_mx6 = _rc6.stack().idxmax()
_tr = _hb.pivot_table(index="RoomType", columns="Status", values="Nights", aggfunc="size").reindex(index=_rooms, columns=_stat).fillna(0).astype(int)
I["2.11.6"] = [LV("Axis = Rows, Legend = Columns: move a field, watch both change", _g2116b, [
    ("Read the grid and the chart", f"{len(_rooms)} groups (room types) × {len(_chans)} colours (channels). Tallest column: {_mx6[0]} via {_mx6[1]}, ₦{int(_rc6.loc[_mx6]):,}"),
    ("Swap them: Channel in @F1, RoomType in @F2", "The same 16 numbers, turned round: the groups are now channels and the colours room types"),
    ("Set @F2 to (none)", "One colour: a plain column chart of the totals. Legend empty = no Columns in the PivotTable"),
    ("Set @F1 to RoomType, @F2 to Status, @F3 to Bookings", f"Cancelled and No-show get their own colours: {int(_tr.Cancelled.sum())} cancellations and {int(_tr['No-show'].sum())} no-shows among the {int(_tr.Stayed.sum())} stays"),
    ("Set @F2 to RoomType too", "✘: the same field cannot sit in both places; Excel moves it instead"),
    ("In the real PivotChart: drag Channel from Legend to Axis in the Field List", "Watch the PivotTable: Channel moves from Columns to Rows at the same moment"),
], reset="Reset: RoomType in @F1; Channel in @F2; Revenue in @F3", dv=[("@F1", _flds), ("@F2", _leg), ("@F3", _meas)],
    cf=_CHK("@F4"),
    chart=dict(type="column", cats=f"@B{_h6 + 1}:@B{_b6}", vals=[f"@{c}{_h6 + 1}:@{c}{_b6}" for c in "DEFG"], names=[f"@{c}{_h6}" for c in "DEFG"],
               title="Axis = PivotTable Rows · Legend = PivotTable Columns", y_fmt="#,##0", legend=True, height=280))]

# ---------------------------------------------------------------- 2.11.7 two-way sync: predict
_sync = [("Filter the chart's Channel button to OTA", "Yes", "The PivotTable shows only OTA too: there is one filter, shared"),
         ("Sort the PivotTable Largest to Smallest", "Yes", "The columns re-order to match"),
         ("Drag Channel from Rows to Columns in the PivotTable", "Yes", "Channel moves from the Axis to the Legend"),
         ("Change Revenue to Average (Value Field Settings)", "Yes", "The columns become averages"),
         ("Change the chart type to Bar", "No", "Chart type belongs to the chart; the PivotTable layout stays"),
         ("Make the PivotTable's numbers bold and red", "No", "Cell formatting stays in the cells"),
         ("Delete the PivotTable", "No", "The chart stays, but turns into a normal chart with frozen numbers")]
_g2117 = [[H("Action", span=4), None, None, None, H("Does the other one change?", span=2), None, H("Check"), H("Why", span=5)]]
for i, (a, yn, why) in enumerate(_sync, 2):
    _g2117.append([C(a, span=4), None, None, None, IN(None, span=2), None, CHK(tick(f"@F{i}", yn).replace("✘ think again", f"✘ {yn}")),
                   OUT(f'=IF(@F{i}="","",{_x(why)})', span=5, ans="")])
_n7 = len(_sync) + 1
_g2117 += [[None], [SP("Class score"), None, None, None, OUT(f'=COUNTIF(@H2:@H{_n7},"✔*")&" / {len(_sync)}"', ans=f"0 / {len(_sync)}")]]
_ny = sum(1 for s in _sync if s[1] == "Yes")
I["2.11.7"] = [LV("Two-way sync: predict before you click", _g2117, [
    ("Read each action. The class votes Yes or No; type it in column F", "A tick or the right answer, and the reason in column I"),
    ("Do the first action on the real PivotChart (Channel button > OTA)", "The PivotTable filters at the same moment"),
    ("Clear the filter in the PivotTable instead", "The chart shows every channel again: it works both ways"),
    ("Ask: 'What is the rule?'", f"The {_ny} Yes actions change the data or layout (filters, sorts, fields, summaries). Looks (chart type, cell colours) stay where you made them"),
    ("Do the last action: delete the PivotTable (Ctrl+Z after)", "The chart keeps its columns but loses its field buttons: it is a normal chart now"),
], reset=f"Reset: select @F2:@F{_n7} and press Delete", dv=[(f"@F2:@F{_n7}", ["Yes", "No"])], cf=_CHK(f"@H2:@H{_n7}"))]

# ---------------------------------------------------------------- 2.11.8 formatting: a title that states the finding
_mrow = lambda r: f'SUMPRODUCT((tBookingsPC[RoomType]=@B{r})*{_mcol("@$F$1")})'
_g2118 = [[SP("Values"), None, None, None, IN("Revenue", span=2)],
          [SP("Default title Excel gives you"), None, None, None, TY("Total", span=2)],
          [SP("Title that states the finding (live)"), None, None, None, None]]
_t8 = len(_g2118)
_g2118 += [[None], [H("RoomType", span=2), None, H("Value", span=2)]]
_a8 = len(_g2118) + 1
for rm in _rooms:
    r = len(_g2118) + 1
    _g2118.append([C(rm, span=2), None, OUT("=" + _mrow(r), "#,##0", span=2, ans=int(_rv[rm]))])
_b8 = len(_g2118)
_rng8 = (f"@D{_a8}:@D{_b8}", f"@B{_a8}:@B{_b8}")
_g2118[_t8 - 1][4] = OUT(f'=INDEX({_rng8[1]},MATCH(MAX({_rng8[0]}),{_rng8[0]},0))&" rooms lead on "&LOWER(@F1)&": "&TEXT(MAX({_rng8[0]})/SUM({_rng8[0]}),"0%")&" of the total"',
                         span=8, ans=f"{_t1[0]} rooms lead on revenue: {_t1[1] / _rv.sum():.0%} of the total")
_clut = [("Title states the finding", "Yes"), ("Data labels on the columns", "Yes"), ("Gridlines removed (the labels carry the numbers)", "Yes"),
         ("Field buttons hidden before sharing", "Yes"), ("Legend removed (only one series)", "Yes"), ("3-D effect added", "No")]
_g2118 += [[None], [H("Clutter check", span=4), None, None, None, H("Done?"), H("Check")]]
_c8 = len(_g2118) + 1
for q, good in _clut:
    r = len(_g2118) + 1
    _g2118.append([C(q, span=4), None, None, None, IN(None), CHK(f'=IF(@F{r}="","",IF(@F{r}="{good}","✔","✘"))')])
_d8 = len(_g2118)
_g2118 += [[SP("Ready to share?"), None, None, None, OUT(f'=IF(COUNTIF(@G{_c8}:@G{_d8},"✔")={len(_clut)},"✔ ready",COUNTIF(@G{_c8}:@G{_d8},"✔")&" / {len(_clut)}")', span=2, ans=f"0 / {len(_clut)}")]]
I["2.11.8"] = [LV("A title that states the finding, and a clutter check", _g2118, [
    ("Compare @F2 with @F3", f"'Total' says nothing. The chart below uses @F3: '{_t1[0]} rooms lead on revenue…'"),
    ("Change @F1 to Bookings", f"The title rewrites itself: {_top(_bk)[0]} rooms lead on bookings ({_top(_bk)[1] / 50:.0%}). It is a formula, so it never goes stale"),
    ("Show how: click the chart title, type = in the formula bar, click @F3, Enter", "The title is now linked to the cell"),
    (f"Go down the clutter check; the class votes Yes or No in @F{_c8}:@F{_d8}", "A ✔ or ✘ per line and a score"),
    (f"Ask: 'Why is 3-D a No?'", "3-D tilts the columns: the back ones look shorter than they are"),
    ("In the real PivotChart: + > Chart Title and Data Labels; PivotChart Analyze > Field Buttons > Hide All", "A chart that can be read in five seconds"),
], reset=f"Reset: Revenue in @F1; select @F{_c8}:@F{_d8} and press Delete", dv=[("@F1", _meas), (f"@F{_c8}:@F{_d8}", ["Yes", "No"])],
    cf=_CHK(f"@G{_c8}:@G{_d8}") + _CHK(f"@F{_d8 + 1}"),
    chart=dict(type="column", cats=f"@B{_a8}:@B{_b8}", vals=[f"@D{_a8}:@D{_b8}"], title_ref="@F3", labels=True, y_fmt="#,##0", height=250))]

# ---------------------------------------------------------------- 2.11.9 choose the chart type
_types = ["Column", "Bar", "Line", "Pie", "Clustered column"]
_sc9 = [("Revenue share of the 4 room types (parts of one whole)", "Pie", "4 slices that add up to 100%: a pie works"),
        ("Bookings per month, March to May", "Line", "Time goes left to right: a line shows the trend"),
        ("Revenue by channel: which is biggest?", "Column", "Comparing a few categories: columns"),
        ("Average bill for 12 diagnoses with long names", "Bar", "Long labels fit along a bar chart's side"),
        ("Revenue by room type, split by channel", "Clustered column", "Two fields: Axis + Legend"),
        ("Sales share of 8 stores", "Bar", "8 slices make a pie unreadable: a sorted bar chart instead")]
_g2119 = [[H("What the chart must show", span=4), None, None, None, H("Chart type", span=2), None, H("Check"), H("Why", span=5)]]
for i, (q, a, why) in enumerate(_sc9, 2):
    _g2119.append([C(q, span=4), None, None, None, IN(None, span=2), None, CHK(tick(f"@F{i}", a).replace("✘ think again", f"✘ {a}")),
                   OUT(f'=IF(@F{i}="","",{_x(why)})', span=5, ans="")])
_n9 = len(_sc9) + 1
_g2119 += [[None], [SP("Class score"), None, None, None, OUT(f'=COUNTIF(@H2:@H{_n9},"✔*")&" / {len(_sc9)}"', ans=f"0 / {len(_sc9)}")],
           [None], [H("RoomType", span=2), None, H("Revenue", span=2), None, H("Share")]]
_a9 = len(_g2119) + 1
for rm in _rooms:
    r = len(_g2119) + 1
    _g2119.append([C(rm, span=2), None, OUT(f"=SUMIFS(tBookingsPC[Revenue],tBookingsPC[RoomType],@B{r})", "#,##0", span=2, ans=int(_rv[rm])), None,
                   OUT(f"=@D{r}/SUM(@$D${_a9}:@$D${_a9 + len(_rooms) - 1})", "pct0", ans=float(_rv[rm] / _rv.sum()))])
_b9 = len(_g2119)
_mo9 = _hb.groupby(pd.to_datetime(_hb.CheckIn).dt.month).size()
I["2.11.9"] = [LV("Which chart type? Six real questions", _g2119, [
    ("Read each question. The class picks a chart type in column F", "A tick or the right type, and why"),
    ("Point at the pie below the table", "; ".join(f"{k} {v / _rv.sum():.0%}" for k, v in _rv.items()) + ": 4 parts of one whole, so a pie is fine"),
    ("Ask about the last question: 'Why not a pie for 8 stores?'", "Eight thin slices of similar size: nobody can compare them. Sorted bars can"),
    ("Ask about months: 'Why a line?'", f"{_mo9.iloc[0]}, {_mo9.iloc[1]}, {_mo9.iloc[2]} bookings in March, April, May: the line shows the drop at a glance"),
    ("In a real PivotChart: Design > Change Chart Type > Pie, then Bar", "Same PivotTable, new picture: the chart type never changes the numbers"),
], reset=f"Reset: select @F2:@F{_n9} and press Delete", dv=[(f"@F2:@F{_n9}", _types)], cf=_CHK(f"@H2:@H{_n9}"),
    chart=dict(type="pie", cats=f"@B{_a9}:@B{_b9}", vals=[f"@D{_a9}:@D{_b9}"], title="Revenue share by room type", labels="pct", height=250, width=420))]

# ---------------------------------------------------------------- 2.11.10 filter and sort: the chart follows the PivotTable order
_so10 = ["Largest to Smallest", "Smallest to Largest", "A to Z"]
_sf = '((tBookingsPC[Status]=@$F$1)+(@$F$1="(All)")>0)'
_g21110 = [[SP("Filter: Status"), None, None, None, IN("(All)", span=2)],
           [SP("Values"), None, None, None, IN("Bookings", span=2)],
           [SP("Sort"), None, None, None, IN("Largest to Smallest", span=2)],
           [SP("Chart title (live)"), None, None, None, OUT('=@F2&" by channel, "&LOWER(@F3)&IF(@F1="(All)",""," ("&@F1&" only)")', span=6,
                                                             ans="Bookings by channel, largest to smallest")],
           [None],
           [H("PivotTable before sorting", span=2), None, H("Value", span=2), None, H("Sorted (what the chart shows)", span=2), None, H("Value", span=2)]]
_a10b = len(_g21110) + 1
_n10 = len(_chans)
_K = f"(@$D${_a10b}:@$D${_a10b + _n10 - 1}-ROW(@$D${_a10b}:@$D${_a10b + _n10 - 1})/1000000)"
_ub = _agg(_hb, "Channel", "Bookings")
_ub_s = _ub.sort_values(ascending=False, kind="stable")
for k, c in enumerate(_chans, 1):
    r = len(_g21110) + 1
    pos = f'CHOOSE(MATCH(@$F$3,{_arr(_so10)},0),MATCH(LARGE({_K},{k}),{_K},0),MATCH(SMALL({_K},{k}),{_K},0),{k})'
    _g21110.append([C(c, span=2), None, OUT(f"=SUMPRODUCT((tBookingsPC[Channel]=@B{r})*{_sf}*{_mcol('@$F$2')})", "#,##0", span=2, ans=int(_ub[c])), None,
                    OUT(f"=INDEX(@$B${_a10b}:@$B${_a10b + _n10 - 1},{pos})", span=2, dyn=True, ans=_ub_s.index[k - 1]), None,
                    OUT(f"=INDEX(@$D${_a10b}:@$D${_a10b + _n10 - 1},{pos})", "#,##0", span=2, dyn=True, ans=int(_ub_s.iloc[k - 1]))])
_b10b = len(_g21110)
_cx = _agg(_hb[_hb.Status == "Cancelled"], "Channel", "Bookings").reindex(_chans, fill_value=0).sort_values(ascending=False, kind="stable")
_rvc = _agg(_hb, "Channel", "Revenue").sort_values(ascending=False)
I["2.11.10"] = [LV("Sort the PivotTable, and the chart re-orders", _g21110, [
    ("Read both tables and the chart", f"Largest to Smallest: {', '.join(f'{k} {v}' for k, v in _ub_s.items())}. The chart reads left to right in the sorted order"),
    ("Change @F3 to A to Z", "The columns go back to alphabetical order: the chart always copies the PivotTable's row order"),
    ("Set @F3 back to Largest to Smallest. Change @F1 to Cancelled", f"Only {int(_cx.sum())} bookings, " + (f"all through {_cx.index[0]}" if (_cx > 0).sum() == 1 else ", ".join(f"{k} {v}" for k, v in _cx.items() if v)) + ": the filter and the sort work together, and the chart follows both"),
    ("Set @F1 to (All) and @F2 to Revenue", f"New order: {', '.join(_rvc.index)}. Walk-in beats Corporate on revenue but not on bookings: the order depends on what you sort by"),
    ("In the real PivotChart: right-click a value in the PivotTable > Sort > Largest to Smallest", "The chart re-orders. You cannot drag columns inside a chart: you sort its PivotTable"),
], reset="Reset: (All) in @F1; Bookings in @F2; Largest to Smallest in @F3", dv=[("@F1", ["(All)"] + _stat), ("@F2", _meas), ("@F3", _so10)],
    chart=dict(type="column", cats=f"@F{_a10b}:@F{_b10b}", vals=[f"@H{_a10b}:@H{_b10b}"], title_ref="@F4", labels=True, y_fmt="#,##0", height=250))]

# ---------------------------------------------------------------- 2.11.11 one recipe, three datasets
_wd = B("2.11.11")                                   # tWardPc
_wards = _srt(_wd.Ward)
_wa = _wd.groupby("Ward").LOS.mean()
_ds = ["Retail", "Hotel", "Hospital"]
_lists = [_stores, _rooms, _wards]
_m11 = f"MATCH(@$F$1,{_arr(_ds)},0)"
_g21111 = [[SP("Dataset"), None, None, None, IN("Hospital", span=2)],
           [SP("Table"), None, None, None, OUT(f'=CHOOSE({_m11},"tSales","tBookingsPC","tWardPc")', span=2, ans="tWardPc")],
           [SP("Axis (Rows)"), None, None, None, OUT(f'=CHOOSE({_m11},"Store","RoomType","Ward")', span=2, ans="Ward")],
           [SP("Values"), None, None, None, OUT(f'=CHOOSE({_m11},"Sum of Sales","Sum of Revenue","Average of LOS")', span=2, ans="Average of LOS")],
           [SP("Chart title (live)"), None, None, None, None],
           [None],
           [H("Axis item", span=2), None, H("Value", span=2)]]
_a11b = len(_g21111) + 1
for k in range(1, 9):
    r = len(_g21111) + 1
    labs = [_x(l[k - 1]) if k <= len(l) else '""' for l in _lists]
    v = round(float(_wa[_wards[k - 1]]), 4) if k <= len(_wards) else ""
    _g21111.append([OUT(f"=CHOOSE({_m11},{','.join(labs)})", span=2, ans=_wards[k - 1] if k <= len(_wards) else ""), None,
                    OUT(f'=IF(@B{r}="","",CHOOSE({_m11},SUMIFS(tSales[Sales],tSales[Store],@B{r}),SUMIFS(tBookingsPC[Revenue],tBookingsPC[RoomType],@B{r}),'
                        f'AVERAGEIFS(tWardPc[LOS],tWardPc[Ward],@B{r})))', "[<100]0.0;#,##0", span=2, ans=v)])
_b11b = len(_g21111)
_R = (f"@B{_a11b}:@B{_b11b}", f"@D{_a11b}:@D{_b11b}")
_w1 = _top(_wa)
_g21111[4][4] = OUT(f'=INDEX({_R[0]},MATCH(MAX({_R[1]}),{_R[1]},0))&CHOOSE({_m11}," sells the most: ₦"&TEXT(MAX({_R[1]}),"#,##0"),'
                    f'" rooms earn the most: ₦"&TEXT(MAX({_R[1]}),"#,##0")," ward has the longest stays: "&TEXT(MAX({_R[1]}),"0.0")&" days")',
                    span=6, ans=f"{_w1[0]} ward has the longest stays: {_wa.max():.1f} days")
_g21111 += [[None], [N("The same steps every time: click in the table > Insert > PivotChart > field to Axis > field to Values (> Value Field Settings if it should not be Sum)", span=12)]]
_ws = _wd.groupby("Ward").LOS.sum()
I["2.11.11"] = [LV("One recipe, three datasets", _g21111, [
    ("Read the Hospital view (tWardPc above)", f"{_w1[0]} has the longest average stay ({_wa.max():.1f} days); " + ", ".join(f"{k} {v:.1f}" for k, v in _wa.sort_values(ascending=False).items() if k != _w1[0])),
    ("Ask: 'Why Average, not Sum?'", f"Sum would crown {_ws.idxmax()} ({int(_ws.max())} days) only because it has {int((_wd.Ward == _ws.idxmax()).sum())} of the {len(_wd)} patients"),
    ("Change @F1 to Hotel", f"tBookingsPC, RoomType, Sum of Revenue: {_t1[0]} ₦{_t1[1]:,}. The title rewrites itself"),
    ("Change @F1 to Retail", f"tSales (2.10), 8 stores: {_st.idxmax()} sells the most (₦{int(_st.max()):,})"),
    ("Ask: 'What changed between the three?'", "Only the table and two fields. The recipe on the note line is the same every time"),
    ("Build the Hospital chart for real from tWardPc", "The same four averages as the Hospital view"),
], reset="Reset: Hospital in @F1", dv=[("@F1", _ds)],
    chart=dict(type="column", cats=f"@B{_a11b}:@B{_b11b}", vals=[f"@D{_a11b}:@D{_b11b}"], title_ref="@F5", labels=True, height=260))]


LIVE = {k: (v if isinstance(v, dict) else dict(live=v)) for k, v in I.items()}
