"""Excel desktop (Excel 2021 and later) compatibility scan of generated .xlsx files.

Looks for the things that make Excel say "We found a problem with some content ... Do you want us to try to recover?"
(repair) and for things Excel 2021 cannot calculate.

    python3 _build/rev/excel_compat.py <file.xlsx> [...]        (no argument = every .xlsx in the pack)

REPAIR-level problems (exit code 1):
  * row height above 409 pt, column width above 255
  * overlapping merged ranges; merged ranges that cut a table; overlapping tables
  * table header cells that differ from the table's column names; duplicate / blank column names
  * duplicate table names; table names that clash with defined names
  * structured references (tName[Col]) to a table or column that does not exist in the workbook
  * [#This Row] / [@Col] references outside a table
  * structured references inside data validation or conditional formatting (Excel forbids them)
  * data-validation lists longer than 255 characters; overlapping data validation ranges
  * formulas longer than 8,192 characters or with unbalanced brackets / quotes
  * text longer than 32,767 characters; hyperlink targets longer than 255 characters
  * references to sheets that do not exist (Excel treats them as external links)
  * generated PivotTable, slicer, timeline or external-link parts
  * formulas whose cached value is an untyped empty <v></v>
WARNING-level (reported, exit code unchanged):
  * functions that Excel 2021 does not have (shown as #NAME? there). XLOOKUP, XMATCH, FILTER, UNIQUE, SORT, SORTBY,
    SEQUENCE, RANDARRAY and LET are in Excel 2021, so they are allowed
  * spilling dynamic-array formulas whose spill range hits a merged range or a table (#SPILL! in Excel)
"""
from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
      "rel": "http://schemas.openxmlformats.org/package/2006/relationships"}
IN_2021 = {"XLOOKUP", "XMATCH", "FILTER", "UNIQUE", "SORT", "SORTBY", "SEQUENCE", "RANDARRAY", "LET"}
NEW_FUNCS = {"LAMBDA",
             "TEXTSPLIT", "TEXTBEFORE", "TEXTAFTER", "VSTACK", "HSTACK", "TAKE", "DROP", "CHOOSECOLS", "CHOOSEROWS",
             "TOCOL", "TOROW", "WRAPROWS", "WRAPCOLS", "EXPAND", "MAP", "REDUCE", "SCAN", "BYROW", "BYCOL", "MAKEARRAY",
             "ISOMITTED", "ARRAYTOTEXT", "VALUETOTEXT", "IMAGE", "GROUPBY", "PIVOTBY", "PERCENTOF", "REGEXTEST",
             "REGEXEXTRACT", "REGEXREPLACE", "TRIMRANGE"}


def col2n(c):
    n = 0
    for ch in c:
        n = n * 26 + ord(ch) - 64
    return n


def rng(ref):
    ref = ref.replace("$", "")
    a, _, b = ref.partition(":")
    b = b or a
    m1, m2 = re.match(r"([A-Z]+)(\d+)", a), re.match(r"([A-Z]+)(\d+)", b)
    return (int(m1.group(2)), col2n(m1.group(1)), int(m2.group(2)), col2n(m2.group(1)))


def overlap(x, y):
    return not (x[2] < y[0] or y[2] < x[0] or x[3] < y[1] or y[3] < x[1])


def inside(r, c, x):
    return x[0] <= r <= x[2] and x[1] <= c <= x[3]


def strip_strings(f):
    return re.sub(r'"(?:[^"]|"")*"', '""', f)


def scan(path):
    z = zipfile.ZipFile(path)
    names = set(z.namelist())
    errs, warns = [], []
    sst = []
    if "xl/sharedStrings.xml" in names:
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
            sst.append("".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")))
    for n in names:
        if n.startswith(("xl/pivotTables/", "xl/pivotCache/", "xl/slicers/", "xl/timelines/", "xl/externalLinks/")):
            errs.append(f"part {n}: generated PivotTable / slicer / external-link XML is not allowed (Excel may repair it)")
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    sheets = []
    for s in wb.find("m:sheets", NS):
        tgt = rels[s.get(f"{{{NS['r']}}}id")]
        sheets.append((s.get("name"), "xl/" + tgt.lstrip("/").replace("xl/", "")))
    sheet_names = {n.lower() for n, _ in sheets}
    defined = {d.get("name").lower() for d in (wb.find("m:definedNames", NS) or [])}

    # ---- tables
    tables = {}            # lower name -> (name, sheet, range, [cols])
    per_sheet_tables = {}
    for sname, spath in sheets:
        relp = spath.replace("worksheets/", "worksheets/_rels/") + ".rels"
        if relp not in names:
            continue
        for r in ET.fromstring(z.read(relp)):
            if r.get("Type", "").endswith("/table"):
                tp = "xl/" + r.get("Target").replace("../", "")
                t = ET.fromstring(z.read(tp))
                cols = [c.get("name") for c in t.find("m:tableColumns", NS)]
                nm = t.get("name")
                if nm.lower() in tables:
                    errs.append(f"duplicate table name {nm}")
                if nm.lower() in defined:
                    errs.append(f"table name {nm} clashes with a defined name")
                if len({c.lower() for c in cols}) != len(cols) or any(not (c or "").strip() for c in cols):
                    errs.append(f"table {nm}: duplicate or blank column names {cols}")
                tables[nm.lower()] = (nm, sname, rng(t.get("ref")), cols, t.get("headerRowCount", "1") != "0",
                                      t.get("totalsRowCount", "0") != "0")
                per_sheet_tables.setdefault(sname, []).append(nm.lower())

    struct = re.compile(r"(?<![A-Za-z0-9_.])([A-Za-z_][A-Za-z0-9_.]*)\[(\[?[^\]]*\]?(?:,\s*\[[^\]]*\])*)\]")

    def check_struct(f, where, sname, r, c, allow_this_row):
        for m in struct.finditer(strip_strings(f)):
            tn, inner = m.group(1), m.group(2)
            if tn.lower() not in tables:
                errs.append(f"{where}: unknown table {tn} in {f[:90]}")
                continue
            cols = {x.lower() for x in tables[tn.lower()][3]}
            for part in re.findall(r"\[([^\]]*)\]", "[" + inner + "]" if not inner.startswith("[") else inner):
                p = part.strip()
                if p.startswith("#") or not p:
                    if p.lower() == "#totals" and not tables[tn.lower()][5]:
                        errs.append(f"{where}: {tn}[#Totals] but the table has no total row")
                    continue
                for piece in p.split(":"):
                    piece = piece.strip().strip("[]").replace("'", "")
                    if piece and not piece.startswith("#") and piece.lower() not in cols:
                        errs.append(f"{where}: table {tn} has no column [{piece}]")
        if re.search(r"\[#This Row\]|\[@", f) and not allow_this_row:
            # a bare this-row reference is only valid inside a table
            ok = any(inside(r, c, tables[t][2]) for t in per_sheet_tables.get(sname, []))
            if not ok:
                errs.append(f"{where}: this-row reference outside a table: {f[:90]}")

    def check_formula(f, where, sname, r, c):
        if len(f) > 8192:
            errs.append(f"{where}: formula longer than 8192 characters")
        s = strip_strings(f)
        if f.count('"') % 2:
            errs.append(f"{where}: unbalanced quotes: {f[:90]}")
        if s.count("(") != s.count(")") or s.count("[") != s.count("]"):
            errs.append(f"{where}: unbalanced brackets: {f[:90]}")
        for m in re.finditer(r"(?:'((?:[^']|'')+)'|([A-Za-z_][A-Za-z0-9_.]*))!", s):
            sh = (m.group(1) or m.group(2)).replace("''", "'")
            if sh.lower() not in sheet_names and not sh.startswith("["):
                errs.append(f"{where}: reference to missing sheet {sh!r}: {f[:90]}")
        for fn in set(re.findall(r"(?:_xlfn\.|_xlws\.)*([A-Z][A-Z0-9.]*)\(", s)):
            if fn in NEW_FUNCS:
                warns.append(f"{where}: {fn} is not in Excel 2021")
        check_struct(f, where, sname, r, c, False)

    for sname, spath in sheets:
        root = ET.fromstring(z.read(spath))
        merges = [rng(m.get("ref")) for m in root.iter(f"{{{NS['m']}}}mergeCell")]
        for i in range(len(merges)):
            for j in range(i + 1, len(merges)):
                if overlap(merges[i], merges[j]):
                    errs.append(f"{sname}: overlapping merged ranges {merges[i]} {merges[j]}")
        tl = per_sheet_tables.get(sname, [])
        for t in tl:
            tr = tables[t][2]
            for mr in merges:
                if overlap(tr, mr):
                    errs.append(f"{sname}: merged range {mr} cuts table {tables[t][0]}")
        for i in range(len(tl)):
            for j in range(i + 1, len(tl)):
                if overlap(tables[tl[i]][2], tables[tl[j]][2]):
                    errs.append(f"{sname}: tables {tl[i]} and {tl[j]} overlap")
        for col in root.iter(f"{{{NS['m']}}}col"):
            if float(col.get("width", 0)) > 255:
                errs.append(f"{sname}: column width {col.get('width')} > 255")
        header_cells = {}
        for t in tl:
            nm, _, tr, cols, has_hdr, _ = tables[t]
            if has_hdr:
                for k, cn in enumerate(cols):
                    header_cells[(tr[0], tr[1] + k)] = (nm, cn)
        seen_hdr = set()
        for row in root.iter(f"{{{NS['m']}}}row"):
            ht = row.get("ht")
            if ht and float(ht) > 409:
                errs.append(f"{sname}: row {row.get('r')} height {ht} > 409")
            for cel in row.findall("m:c", NS):
                ref = cel.get("r")
                m = re.match(r"([A-Z]+)(\d+)", ref)
                r, c = int(m.group(2)), col2n(m.group(1))
                f = cel.find("m:f", NS)
                v = cel.find("m:v", NS)
                if f is not None and v is not None and not (v.text or "") and cel.get("t") is None:
                    errs.append(f"{sname}!{ref}: formula with an untyped empty cached value <v></v>")
                if cel.get("cm") is not None and f is not None and ":" in (f.get("ref") or ""):
                    sp = rng(f.get("ref"))
                    if any(overlap(sp, mr) for mr in merges) or any(overlap(sp, tables[t][2]) for t in tl):
                        warns.append(f"{sname}!{ref}: spill range {f.get('ref')} hits a merged range or a table (#SPILL!)")
                if (r, c) in header_cells:
                    nm, cn = header_cells[(r, c)]
                    seen_hdr.add((r, c))
                    txt = None
                    if cel.get("t") == "s" and v is not None:
                        txt = sst[int(v.text)]
                    elif cel.get("t") == "inlineStr":
                        txt = "".join(x.text or "" for x in cel.iter(f"{{{NS['m']}}}t"))
                    elif cel.get("t") == "str" and v is not None:
                        txt = v.text
                    if f is not None or txt != cn:
                        errs.append(f"{sname}!{ref}: header of table {nm} is {txt!r}, expected {cn!r}")
                if cel.get("t") == "s" and v is not None and len(sst[int(v.text)]) > 32767:
                    errs.append(f"{sname}!{ref}: text longer than 32767")
                if f is not None and f.text:
                    in_table = any(inside(r, c, tables[t][2]) for t in tl)
                    if in_table:
                        check_struct(f.text, f"{sname}!{ref}", sname, r, c, True)
                        ff = f.text
                        if len(ff) > 8192:
                            errs.append(f"{sname}!{ref}: formula too long")
                    else:
                        check_formula(f.text, f"{sname}!{ref}", sname, r, c)
        for k, (nm, cn) in header_cells.items():
            if k not in seen_hdr:
                errs.append(f"{sname}: header cell of table {nm} column {cn!r} is empty")
        dvs = []
        for dv in root.iter(f"{{{NS['m']}}}dataValidation"):
            f1 = dv.find("m:formula1", NS)
            if f1 is not None and f1.text:
                if dv.get("type") == "list" and f1.text.startswith('"') and len(f1.text) - 2 > 255:
                    errs.append(f"{sname}: validation list longer than 255 characters at {dv.get('sqref')}")
                if struct.search(strip_strings(f1.text)):
                    errs.append(f"{sname}: structured reference in data validation {f1.text[:60]}")
            for sq in dv.get("sqref").split():
                x = rng(sq)
                for y, other in dvs:
                    if overlap(x, y):
                        errs.append(f"{sname}: overlapping data validation {sq} / {other}")
                        break
                dvs.append((x, sq))
        for cf in root.iter(f"{{{NS['m']}}}cfRule"):
            for fe in cf.findall("m:formula", NS):
                if fe.text and struct.search(strip_strings(fe.text)):
                    errs.append(f"{sname}: structured reference in conditional formatting {fe.text[:60]}")
        relp = spath.replace("worksheets/", "worksheets/_rels/") + ".rels"
        targets = {}
        if relp in names:
            targets = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read(relp))}
        for h in root.iter(f"{{{NS['m']}}}hyperlink"):
            loc = h.get("location") or targets.get(h.get(f"{{{NS['r']}}}id"), "")
            if len(loc) > 255:
                errs.append(f"{sname}: hyperlink target longer than 255 characters")
            if h.get("location"):
                mm = re.match(r"'?((?:[^']|'')+?)'?!", h.get("location"))
                if mm and mm.group(1).replace("''", "'").lower() not in sheet_names:
                    errs.append(f"{sname}: hyperlink to missing sheet {h.get('location')}")
    return errs, warns


def main(paths):
    bad = 0
    for p in paths:
        errs, warns = scan(p)
        uniq_w = sorted(set(w.split(": ", 1)[1] for w in warns))
        print(f"{Path(p).name}: {len(errs)} repair problems, {len(warns)} Excel-2021 warnings {uniq_w[:6]}")
        for e in errs[:25]:
            print("   ", e)
        if len(errs) > 25:
            print(f"    ... {len(errs) - 25} more")
        bad += bool(errs)
    return bad


if __name__ == "__main__":
    ps = sys.argv[1:] or sorted(str(p) for p in Path(__file__).resolve().parents[2].joinpath("ETEH_Bootcamp_Pack").rglob("*.xlsx"))
    sys.exit(1 if main(ps) else 0)
