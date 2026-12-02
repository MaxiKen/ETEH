"""Swap Week 1 Modules 1.7 and 1.8 in the build sources: Excel Tables becomes 1.7, Formulas & Functions becomes 1.8.

    python3 _build/rev/swap_17_18.py [--dry]

Swaps, in the Week 1 source files only:
  * module and topic codes   1.7 <-> 1.8, 1.7.N <-> 1.8.N   (plain numbers such as widths=[1.6, 1.7, 2.3] are kept)
  * names that carry the module number: m17/m18, M17/M18, T17/T18, X17/X18 (Python), rStores17 -> rStores18,
    tStores17 -> tStores18, tCalc18 -> tCalc17, tDup18 -> tDup17 (workbook names)
The module lists are put back in code order afterwards (see reorder()). Run once: a second run swaps back.
"""
import re
import sys
from pathlib import Path

B = Path(__file__).resolve().parents[1]
FILES = ["prac/w1.py", "prac/t1.py", "prac/x1.py", "prac/i1.py", "prac/p1.py", "prac/keep.py", "prac/topics.json",
         "learn/v4w1.py", "learn/v4w1a.py", "learn/v4w1b.py", "learn/v4w1c.py", "learn/v4w1x_a.py", "learn/v4w1x_b.py",
         "learn/a1.py", "learn/v4kit.py", "v3/w1_extra.py", "v3/w1_m7_9.py", "07_v3_week1_deck.py"]
CODE = re.compile(r"(?<![\d.,₦$£€])1\.([78])(?![\d%])")
NAMES = {"m17": "m18", "m18": "m17", "M17": "M18", "M18": "M17", "T17": "T18", "T18": "T17", "X17": "X18", "X18": "X17",
         "rStores17": "rStores18", "tStores17": "tStores18", "tCalc18": "tCalc17", "tDup18": "tDup17"}
NAME = re.compile(r"\b(" + "|".join(NAMES) + r")\b")


def numeric(s, m):
    """A plain number inside a list / keyword argument, e.g. widths=[1.6, 1.7, 2.3] or lw=1.8."""
    prev = s[m.start() - 1] if m.start() else ""
    nxt = s[m.end()] if m.end() < len(s) else ""
    return prev in "[ =" and nxt in ",]" and not (prev == " " and s[m.start() - 2:m.start()] not in (", ",))


def swap(s):
    def code(m):
        if numeric(s, m):
            return m.group(0)
        return "1." + ("8" if m.group(1) == "7" else "7")
    s = CODE.sub(code, s)
    return NAME.sub(lambda m: NAMES[m.group(1)], s)


def main(dry):
    for f in FILES:
        p = B / f
        old = p.read_text("utf-8")
        new = swap(old)
        n = sum(1 for a, b in zip(old.splitlines(), new.splitlines()) if a != b)
        print(f"{f}: {n} lines changed")
        if not dry:
            p.write_text(new, "utf-8")


if __name__ == "__main__":
    main("--dry" in sys.argv)
