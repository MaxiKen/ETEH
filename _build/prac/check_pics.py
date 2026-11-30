"""Check that no picture covers a non-empty cell: python3 prac/check_pics.py W..."""
import os, sys, openpyxl
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "ETEH_Bootcamp_Pack", "00_Tutor_Practicals")
bad = tot = 0
for w in sys.argv[1:]:
    wb = openpyxl.load_workbook(os.path.join(OUT, f"ETEH_Week{w}_Practicals.xlsx"))
    for ws in wb:
        for im in ws._images:
            tot += 1
            a = im.anchor._from
            r0 = a.row + 1
            rows = -(-(im.height + 12) // 20)
            for r in range(r0, r0 + rows):
                for c in range(2, 15):
                    v = ws.cell(r, c).value
                    if v not in (None, ""):
                        bad += 1
                        print(f"W{w} {ws.title} picture at row {r0} covers {ws.cell(r, c).coordinate}: {str(v)[:40]}")
                        break
print(f"pictures: {tot}, overlaps: {bad}")
