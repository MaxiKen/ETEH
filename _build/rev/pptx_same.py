"""Compare two decks slide by slide: every text run (shapes, tables, groups) and the speaker notes.

    python3 _build/rev/pptx_same.py OLD.pptx NEW.pptx [--max N]
"""
import sys

from pptx import Presentation


def shape_texts(sh):
    out = []
    if sh.shape_type == 6:  # group
        for s in sh.shapes:
            out += shape_texts(s)
    if getattr(sh, "has_text_frame", False) and sh.has_text_frame:
        out.append(sh.text_frame.text)
    if getattr(sh, "has_table", False) and sh.has_table:
        for r in sh.table.rows:
            out.append(" | ".join(c.text for c in r.cells))
    if getattr(sh, "has_chart", False) and sh.has_chart:
        ch = sh.chart
        out.append("CHART " + " ".join(str(c) for c in ch.plots[0].categories) if ch.plots else "CHART")
    return out


def dump(p):
    pr = Presentation(p)
    slides = []
    for s in pr.slides:
        t = []
        for sh in s.shapes:
            t += shape_texts(sh)
        notes = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ""
        pics = sum(1 for sh in s.shapes if sh.shape_type == 13)
        slides.append((t, notes, pics))
    return slides


def main(a, b, mx=40):
    A, B = dump(a), dump(b)
    diffs = []
    if len(A) != len(B):
        diffs.append(f"slide count {len(A)} -> {len(B)}")
    for i, (x, y) in enumerate(zip(A, B), 1):
        if x[0] != y[0]:
            for j, (u, v) in enumerate(zip(x[0], y[0])):
                if u != v:
                    diffs.append(f"slide {i} text: {u[:80]!r} -> {v[:80]!r}")
            if len(x[0]) != len(y[0]):
                diffs.append(f"slide {i}: {len(x[0])} -> {len(y[0])} text shapes")
        if x[1] != y[1]:
            diffs.append(f"slide {i} notes: {x[1][:80]!r} -> {y[1][:80]!r}")
        if x[2] != y[2]:
            diffs.append(f"slide {i} pictures {x[2]} -> {y[2]}")
    for d in diffs[:mx]:
        print("  " + d)
    print(f"{len(diffs)} differences")
    return diffs


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    mx = 40
    if "--max" in sys.argv:
        mx = int(sys.argv[sys.argv.index("--max") + 1])
        args.remove(str(mx))
    main(args[0], args[1], mx)
