"""Find plain (non-array) formulas that do arithmetic / comparison on whole ranges outside SUMPRODUCT: Excel opens
these with implicit intersection (@) and they can return #VALUE!. Dynamic-array formulas (cm=1) are fine."""
import re
import sys
import zipfile

RNG = r"(?:\$?[A-Z]{1,3}\$?\d+:\$?[A-Z]{1,3}\$?\d+|[A-Za-z_]\w*\[[^\]]+\])"
OP = re.compile(rf"{RNG}\s*[-+*/^<>=&]|[-+*/^<>=&]\s*{RNG}|--\(")
SAFE = re.compile(r"\b(SUMPRODUCT|SUMIFS?|COUNTIFS?|AVERAGEIFS?|MAXIFS|MINIFS)\(")


def strip_safe(f):
    # remove SUMPRODUCT( ... ) bodies (array-native); criteria strings like ">"&x inside COUNTIF are scalars
    out, i = "", 0
    while i < len(f):
        m = re.compile(r"SUMPRODUCT\(").match(f, i)
        if m:
            depth, j = 1, m.end()
            while j < len(f) and depth:
                depth += {"(": 1, ")": -1}.get(f[j], 0)
                j += 1
            i = j
            continue
        out += f[i]
        i += 1
    return re.sub(r'"[^"]*"', '""', out)


bad = 0
for w in sys.argv[1:]:
    p = f"../ETEH_Bootcamp_Pack/00_Tutor_Practicals/ETEH_Week{w}_Practicals.xlsx"
    z = zipfile.ZipFile(p)
    for n in z.namelist():
        if not n.startswith("xl/worksheets/sheet"):
            continue
        x = z.read(n).decode()
        for m in re.finditer(r'<c r="([A-Z]+\d+)"([^>]*)><f>([^<]+)</f>', x):        # plain formulas only (no t="array")
            f = m.group(3).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"')
            g = strip_safe(f)
            g = re.sub(r'(SUMIFS?|COUNTIFS?|AVERAGEIFS?)\(([^()]|\([^()]*\))*\)', "X", g)   # criteria functions take ranges natively
            if OP.search(g):
                bad += 1
                print(f"W{w} {n.split('/')[-1]} {m.group(1)}: ={f}")
print("plain range-arithmetic formulas:", bad)
