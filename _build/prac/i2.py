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


LIVE = {k: (v if isinstance(v, dict) else dict(live=v)) for k, v in I.items()}
