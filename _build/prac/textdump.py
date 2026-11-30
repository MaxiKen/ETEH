"""Print the explanation rows (CONCEPT/THE DATA/CONCLUSION/IN PRACTICE) of a built practicals workbook."""
import openpyxl, sys, os
w = sys.argv[1]; only = sys.argv[2] if len(sys.argv) > 2 else ""; labs = sys.argv[3].split(",") if len(sys.argv) > 3 else ["CONCLUSION", "IN PRACTICE"]
p = os.path.join(os.path.dirname(__file__), "..", "..", "ETEH_Bootcamp_Pack", "00_Tutor_Practicals", f"ETEH_Week{w}_Practicals.xlsx")
wb = openpyxl.load_workbook(p)
for ws in wb.worksheets[1:]:
    code = ""
    for row in ws.iter_rows(min_col=2, max_col=3, values_only=True):
        b, c = row
        if isinstance(b, str) and b[:1].isdigit() and "   " in b:
            code = b.split()[0]
        elif b in labs and code.startswith(only):
            print(code, b[:4], "|", c)
