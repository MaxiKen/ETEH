"""Structural checks for the things (other than formulas) that make Excel 2021 offer to repair a workbook.

    python3 _build/prac/check_structure.py FILE.xlsx [...]

  * number format codes Excel cannot read (e.g. a style name such as "pct1" passed as a format)
  * merged ranges that overlap each other or a table; tables that overlap each other
  * table header cells whose text differs from the table's column name (Excel rewrites the table)
  * dynamic-array formulas (cm="1") without xl/metadata.xml; shared formulas without a master
  * list validations whose literal source is longer than 255 characters or holds a broken quote, or whose items
    were split at a comma (an item that is empty or starts/ends with a space)
  * sheet names longer than 31 characters or holding : \\ / ? * [ ]
Exit code 1 when any problem is found.
"""
from __future__ import annotations

import html
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pkit import valid_num_format  # noqa: E402

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
CELL = re.compile(r"^\$?([A-Z]{1,3})\$?(\d+)$")


def col_n(c):
    n = 0
    for ch in c:
        n = n * 26 + ord(ch) - 64
    return n


def box(ref):
    a, _, b = ref.partition(":")
    b = b or a
    ma, mb = CELL.match(a), CELL.match(b)
    return col_n(ma.group(1)), int(ma.group(2)), col_n(mb.group(1)), int(mb.group(2))


def overlap(p, q):
    return not (p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1])


def scan(path):
    z = zipfile.ZipFile(path)
    names = set(z.namelist())
    probs = []
    st = z.read("xl/styles.xml").decode("utf-8")
    for m in re.finditer(r'<numFmt numFmtId="(\d+)" formatCode="([^"]*)"', st):
        code = html.unescape(m.group(2))
        if not valid_num_format(code):
            probs.append(f"styles: number format {code!r} is not a valid Excel format code")
    sst = []
    if "xl/sharedStrings.xml" in names:
        for si in re.findall(r"<si>(.*?)</si>", z.read("xl/sharedStrings.xml").decode("utf-8"), re.S):
            sst.append(html.unescape("".join(re.findall(r"<t[^>]*>([^<]*)</t>", si))))
    wb = ET.fromstring(z.read("xl/workbook.xml"))
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    has_meta = "xl/metadata.xml" in names
    for s in wb.find("m:sheets", NS):
        sname = s.get("name")
        if len(sname) > 31 or re.search(r"[:\\/?*\[\]]", sname):
            probs.append(f"sheet name {sname!r} is not allowed")
        spath = "xl/" + rels[s.get(f"{{{NS['r']}}}id")].lstrip("/").replace("xl/", "")
        x = z.read(spath).decode("utf-8")
        merges = [box(m) for m in re.findall(r'<mergeCell ref="([^"]+)"', x)]
        merges.sort()
        for i in range(len(merges)):
            for j in range(i + 1, len(merges)):
                if merges[j][0] > merges[i][2]:
                    pass
                if overlap(merges[i], merges[j]):
                    probs.append(f"{sname}: merged ranges overlap {merges[i]} {merges[j]}")
        if 'cm="1"' in x and not has_meta:
            probs.append(f"{sname}: dynamic-array formula without xl/metadata.xml")
        masters = set(re.findall(r'<f t="shared" ref="[^"]+" si="(\d+)"', x))
        for si in set(re.findall(r'<f t="shared" si="(\d+)"\s*/>', x)):
            if si not in masters:
                probs.append(f"{sname}: shared formula si={si} has no master")
        for m in re.finditer(r'<dataValidation\b([^>]*)>(.*?)</dataValidation>', x, re.S):
            if 'type="list"' in m.group(1):
                f1 = re.search(r"<formula1>([^<]*)</formula1>", m.group(2))
                v = html.unescape(f1.group(1)) if f1 else ""
                if v.startswith('"'):
                    if len(v) - 2 > 255:
                        probs.append(f"{sname}: list validation source longer than 255 characters")
                    if not re.fullmatch(r'"[^"]*"', v):
                        probs.append(f"{sname}: list validation literal is broken: {v[:60]}")
                    items = v[1:-1].split(",")
                    if any(i == "" or i != i.strip() for i in items):   # "Early, before ..." was split at its comma
                        sq = re.search(r'sqref="([^"]+)"', m.group(1))
                        probs.append(f"{sname}!{sq.group(1) if sq else '?'}: drop-down item split at a comma: {items[:4]}")
        # cell text by address (for table headers)
        cells = {}
        for m in re.finditer(r'<c r="([A-Z]+\d+)"([^>]*?)(?:/>|>(.*?)</c>)', x, re.S):
            ref, attrs, body = m.group(1), m.group(2), m.group(3) or ""
            if 't="s"' in attrs:
                v = re.search(r"<v>(\d+)</v>", body)
                cells[ref] = sst[int(v.group(1))] if v else ""
            elif 't="inlineStr"' in attrs:
                cells[ref] = html.unescape("".join(re.findall(r"<t[^>]*>([^<]*)</t>", body)))
            elif 't="str"' in attrs:
                v = re.search(r"<v>([^<]*)</v>", body)
                cells[ref] = html.unescape(v.group(1)) if v else ""
            else:
                v = re.search(r"<v>([^<]*)</v>", body)
                cells[ref] = v.group(1) if v else None
        tboxes = []
        rp = spath.replace("worksheets/", "worksheets/_rels/") + ".rels"
        if rp in names:
            for r in ET.fromstring(z.read(rp)):
                if "tables/" in r.get("Target", ""):
                    tp = "xl/tables/" + r.get("Target").split("tables/")[1]
                    t = ET.fromstring(z.read(tp))
                    b = box(t.get("ref"))
                    tboxes.append((t.get("name"), b))
                    cols = [c.get("name") for c in t.find("m:tableColumns", NS)]
                    if len(cols) != b[2] - b[0] + 1:
                        probs.append(f"{sname}: table {t.get('name')} has {len(cols)} columns for a {b[2] - b[0] + 1}-column range")
                    if t.get("headerRowCount", "1") != "0":
                        for k, cn in enumerate(cols):
                            from openpyxl.utils import get_column_letter
                            ref = f"{get_column_letter(b[0] + k)}{b[1]}"
                            got = cells.get(ref)
                            if got is None or str(got) != cn:
                                probs.append(f"{sname}: table {t.get('name')} header {ref} is {got!r}, column name is {cn!r}")
                    if len(set(c.lower() for c in cols)) != len(cols):
                        probs.append(f"{sname}: table {t.get('name')} has duplicate column names")
        for i, (n1, b1) in enumerate(tboxes):
            for n2, b2 in tboxes[i + 1:]:
                if overlap(b1, b2):
                    probs.append(f"{sname}: tables {n1} and {n2} overlap")
            for mb in merges:
                if overlap(b1, mb):
                    probs.append(f"{sname}: merged range {mb} overlaps table {n1}")
    return probs


def main(paths):
    bad = 0
    for p in paths:
        probs = scan(p)
        print(f"{Path(p).name}: {len(probs)} structural problems")
        for q in probs[:30]:
            print("    " + q)
        if len(probs) > 30:
            print(f"    ... {len(probs) - 30} more")
        bad += len(probs)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
