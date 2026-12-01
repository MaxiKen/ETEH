"""One-off XML patch of the built Week 2 Section Examples workbook: two drop-down lists Excel 2021 could not read.

  * 2.3 Connect & Combine, I127 "What Delimiter value goes in Csv.Document for this file?"
    choices "," ";" "|" "#(tab)"  ->  Comma / Semicolon / Pipe / Tab   (answer Pipe)
  * 2.6 PQ Transforms, I228 "What value makes a cell empty in Power Query?"
    choices null / 0 / "" / N/A   ->  null / 0 / Empty text / N/A      (answer null, unchanged)

A list item holding a comma or a quote makes an invalid data-validation formula, so Excel 2021 offers to repair the
file and deletes the drop-down. The sources (learn/v4w2b.py, learn/v4w2d.py) now use the new choices and
learn/lkit.py refuses such items; this script applies the same change to the built workbook, because a full rebuild
needs the _stage dataset pickles. Safe to run twice.

    python3 _build/rev/fix_w2se_delimiter.py
"""
import re
import shutil
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
F = ROOT / "ETEH_Bootcamp_Pack/01_Section_Examples/Week_2/ETEH_Week2_Section_Examples.xlsx"

SST = {  # shared string: old -> new (each used by exactly one cell)
    '<t>What Delimiter value goes in Csv.Document for this file?\n(Choose: "," / ";" / "|" / "#(tab)")</t>':
        "<t>What Delimiter value goes in Csv.Document for this file?\n(Choose: Comma / Semicolon / Pipe / Tab)</t>",
    '<si><t>|"|"|</t></si>': "<si><t>|pipe|</t></si>",
    '<si><t>"|"</t></si>': "<si><t>Pipe</t></si>",
    "<si><t>The pipe.</t></si>": '<si><t>The pipe: Delimiter="|".</t></si>',
    '<t>What value makes a cell empty in Power Query?\n(Choose: null / 0 / "" / N/A)</t>':
        "<t>What value makes a cell empty in Power Query?\n(Choose: null / 0 / Empty text / N/A)</t>",
}
DV = {  # sheet part: (sqref, broken formula1 pattern, new formula1)
    "xl/worksheets/sheet4.xml": ("I127", re.compile(r"<formula1>[^<]*#\(tab\)[^<]*</formula1>"),
                                 '<formula1>"Comma,Semicolon,Pipe,Tab"</formula1>'),
    "xl/worksheets/sheet7.xml": ("I228", re.compile(r'<formula1>"null,0,"",N/A"</formula1>'),
                                 '<formula1>"null,0,Empty text,N/A"</formula1>'),
}


def main():
    zin = zipfile.ZipFile(F)
    sst = zin.read("xl/sharedStrings.xml").decode("utf-8")
    parts = {n: zin.read(n).decode("utf-8") for n in DV}
    if all(new in parts[n] for n, (_, _, new) in DV.items()):
        print("already patched")
        return
    si = re.findall(r"<si>.*?</si>", sst, re.S)
    for old, new in SST.items():
        assert sst.count(old) == 1, old
        k = next(i for i, s in enumerate(si) if old in s)
        uses = sum(len(re.findall(rf'<c r="[A-Z]+\d+"[^>]*t="s"[^>]*><v>{k}</v>', zin.read(n).decode("utf-8")))
                   for n in zin.namelist() if n.startswith("xl/worksheets/sheet"))
        assert uses == 1, (old, uses)
        sst = sst.replace(old, new)
    for n, (sq, pat, new) in DV.items():
        assert len(pat.findall(parts[n])) == 1 and f'sqref="{sq}"><formula1>' in parts[n], n
        parts[n] = pat.sub(new, parts[n])
    tmp = Path(tempfile.mkdtemp()) / F.name
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename == "xl/sharedStrings.xml":
                data = sst.encode("utf-8")
            elif info.filename in parts:
                data = parts[info.filename].encode("utf-8")
            zout.writestr(info, data)
    zin.close()
    shutil.move(tmp, F)
    print("patched", F.name)


if __name__ == "__main__":
    main()
