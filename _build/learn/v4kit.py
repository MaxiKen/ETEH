"""Edition 4 exercise kit: one mini-section at a time, in slide order.

Every module sheet of a Section Examples workbook keeps the approved three-part layout:

    TUTOR SECTION     one block per slide mini-section (same tag and title as the slide): a plain-English note,
                      comparisons, click-by-click steps and a worked example on a small table
    STUDENT SECTION   the same mini-sections, in the same order: easy questions (multiple choice, true/false,
                      yes/no, pick from a list, short answer, number) and "do it in Excel" checklists.
                      A formula question only ever repeats a worked example from the tutor block with the same
                      tag (same steps, different row / store / table) or uses a formula taught earlier.
    SOLUTIONS         at the end of the sheet: every answer with a short "how to get it"

Every question that uses data names: the workbook, the worksheet, the table, the standard dataset name and the full
path inside the pack (plus a hint when finding it is not obvious).

Content files (learn/v4w1.py ...) use it like this:

    k = Kit(b)                                       # b = lkit.LBook (layout "tutor")
    m = k.module("1.1", "1.1 Intro to Analytics", "Introduction to Data Analytics", "what the module covers")
    k.data("Stores25", df, "SuperMart Store Results FY2025", "One SuperMart store, FY2025")
    m.sec("1.1.1", "What is Data?")
    m.say("Data are raw facts ...")
    m.mc("What is data?", [...], "A", "why")
    ...
    k.done()                                         # writes every student section and solutions block
"""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
import pandas as pd
from xlsxwriter.utility import xl_rowcol_to_cell

import lkit
from lkit import DIRECT, GOLD, GREEN, NAVY, TEAL, Ref, _lines
from tutor import TSheet, qualify
from xlhelp import LAST_COL

PACK_NAME = "ETEH_Bootcamp_Pack"

# Target: Excel 2021. XLOOKUP, XMATCH, FILTER, UNIQUE, SORT, SORTBY, SEQUENCE, RANDARRAY and LET are written as live
# formulas. Functions Excel 2021 does NOT have (Microsoft 365 / 2024 only) may be SHOWN in a worked example (formula as
# text, result typed) but never written live: Excel 2021 would show #NAME?.
import re as _re
NEW365 = _re.compile(r"\b(TEXTBEFORE|TEXTAFTER|TEXTSPLIT|LAMBDA|VSTACK|HSTACK|TOCOL|TOROW|TAKE|DROP|CHOOSECOLS|CHOOSEROWS|"
                     r"WRAPROWS|WRAPCOLS|EXPAND|GROUPBY|PIVOTBY|REGEXTEST|REGEXEXTRACT|REGEXREPLACE)\s*\(")


def is365(fx) -> bool:
    return isinstance(fx, str) and fx.startswith("=") and bool(NEW365.search(fx))


def _py(v):
    return v.item() if hasattr(v, "item") else v


def pack_path(p) -> str:
    """Full path of a pack file, from the pack folder, with / separators."""
    from common import PACK
    return "/".join([PACK_NAME, *Path(p).resolve().relative_to(PACK.resolve()).parts])


class Kit:
    def __init__(self, b: lkit.LBook):
        b.v4 = True
        self.b = b
        self.ds: dict[str, dict] = {}          # table / file key -> where it is
        self.extras: dict = {}                 # mini-section tag -> fn(m, k): extra tutor practice + questions
        self.fxseen: set = set()               # every worked / question formula so far (extras skip repeats)
        self.fxbase: set = set()               # the same, outside the extras (saved so extras also avoid later ones)
        self._inx = False
        self.mods: list[Mod] = []
        self.book_path = pack_path(b.path)
        self.xb = b.xb
        _formats(self)

    # ------------------------------------------------------------------ datasets
    def data(self, name, df, dataset, desc, fmts=None, widths=None, used_in="", calc=None, hint=None):
        """Data_<name> sheet with table t<name> in A1, registered under its standard dataset name."""
        ref = self.b.data(name, df, desc, fmts=fmts, widths=widths, used_in=used_in, calc=calc)
        self.ds[ref.table] = dict(kind="table", table=ref.table, sheet=ref.sheet, cell="A1", dataset=dataset,
                                  book=self.b.filename, path=self.book_path, rows=len(df),
                                  hint=hint or f"Click the sheet tab {ref.sheet} at the bottom of the Excel window.")
        return ref

    def file(self, key, src, dataset, code, hint=None, name=None):
        """An external file (CSV, TXT, database, folder ...) copied into Module_<code>_Files next to the workbook."""
        src = Path(src)
        folder = f"Module_{code}_Files"
        fname = name or src.name
        self.b.copy_jobs.append((folder, [src]))
        dest = Path(self.b.path).parent / folder / fname
        self.ds[key] = dict(kind="file", file=fname + ("/ (a folder)" if src.is_dir() else ""), folder=folder,
                            dataset=dataset, path=pack_path(dest.parent) + "/" + fname, hint=hint)
        return key

    def where(self, key, hint=None, extra=None):
        d = self.ds[key]
        if d["kind"] == "table":
            s = (f"Workbook: {d['book']}  ›  Worksheet: {d['sheet']}  ›  Table: {d['table']} (starts in cell {d['cell']})\n"
                 f"Dataset: {d['dataset']}   ·   Path: {d['path']}")
        elif d["kind"] == "range":
            s = (f"Workbook: {d['book']}  ›  Worksheet: {d['sheet']}  ›  Range: {d['rng']} (a plain range, not an Excel "
                 f"table)\nDataset: {d['dataset']}   ·   Path: {d['path']}")
        else:
            s = (f"File: {d['file']}  ›  Folder: {d['folder']}\n"
                 f"Dataset: {d['dataset']}   ·   Path: {d['path']}")
        if extra:
            s += f"\n{extra}"
        h = hint if hint is not None else d.get("hint")
        if h:
            s += f"\nHint: {h}"
        return s

    def module(self, code, sheet, title, learned):
        m = Mod(self, self.b.module(code, sheet, title, learned))
        self.mods.append(m)
        return m

    def done(self):
        for m in self.mods:
            m.render()


def _formats(k):
    wb, base = k.b.wb, k.b.base
    f = wb.add_format
    k.X = {
        "step_no": f({**base, "bold": True, "font_color": "white", "bg_color": TEAL, "align": "center", "border": 1}),
        "step": f({**base, "text_wrap": True, "border": 1, "border_color": "#D5DEE6"}),
        "say": f({**base, "text_wrap": True, "bg_color": "#EAF2F8", "border": 1, "border_color": "#D5DEE6"}),
        "key": f({**base, "text_wrap": True, "bold": True, "font_color": NAVY, "bg_color": "#FFF4C2", "border": 1,
                  "border_color": GOLD}),
        "tip": f({**base, "text_wrap": True, "bg_color": "#E3F4E1", "font_color": "#1B5E20", "border": 1,
                  "border_color": "#B7DDB0"}),
        "warn": f({**base, "text_wrap": True, "bg_color": "#FBE3E4", "font_color": "#7B1F28", "border": 1,
                   "border_color": "#E8B4B8"}),
        "lab": f({**base, "bold": True, "font_color": TEAL, "bottom": 1, "bottom_color": TEAL}),
        "hdr": f({**base, "bold": True, "font_color": "white", "bg_color": TEAL, "border": 1, "text_wrap": True,
                  "valign": "vcenter"}),
        "cell": f({**base, "text_wrap": True, "border": 1, "border_color": "#BBBBBB"}),
        "cellb": f({**base, "text_wrap": True, "border": 1, "border_color": "#BBBBBB", "bold": True}),
        "code": f({"font_name": "Consolas", "font_size": 10, "text_wrap": True, "valign": "top", "bg_color": "#F2F2F2",
                   "border": 1, "border_color": "#BBBBBB", "font_color": "#0B5394"}),
        "sub": f({**base, "bold": True, "font_color": NAVY, "bg_color": "#FFF4C2", "border": 1, "border_color": GOLD,
                  "text_wrap": True, "valign": "vcenter"}),
        "sublink": f({**base, "bold": True, "font_color": "blue", "underline": 1, "bg_color": GOLD, "align": "center",
                      "border": 1, "valign": "vcenter"}),
        "q": f({**base, "text_wrap": True, "border": 1, "border_color": "#BBBBBB"}),
        "ref": f({**base, "italic": True, "font_color": "#0B5394", "font_size": 9}),
        "qtext": f({**base}),
        "ans": f({**base, "text_wrap": True, "bold": True, "border": 1, "border_color": "#2E7D32", "bg_color": GREEN}),
        "how": f({**base, "text_wrap": True, "border": 1, "border_color": "#BBBBBB"}),
        "see": f({**base, "italic": True, "text_wrap": True, "font_color": "#555555", "border": 1, "border_color": "#D5DEE6"}),
        "in": f({**base, "bg_color": "#FFFFFF", "border": 2, "border_color": GOLD, "text_wrap": True}),
        "qno": k.b.F["qno"],
        "turn": f({**base, "bold": True, "font_color": NAVY, "bg_color": GOLD, "align": "center", "valign": "vcenter",
                   "border": 1}),
    }


class Mod:
    """Writer for one module sheet."""

    def __init__(self, kit: Kit, ls: lkit.LSheet):
        self.k, self.ls, self.ws, self.X = kit, ls, ls.ws, kit.X
        self.s = None                     # TSheet, made when the tutor section starts
        self.groups: list[dict] = []      # one per mini-section: tag, title, row, items
        self.used: list[str] = []         # dataset keys used on this sheet (for the gold box)
        self.tag = self.title = ""
        self.tables: dict = {}            # name -> T, for tables / ranges written on this sheet

    # ------------------------------------------------------------------ helpers
    @property
    def r(self):
        return self.s.r

    @r.setter
    def r(self, v):
        self.s.r = v

    def _use(self, key):
        if key and key not in self.used:
            self.used.append(key)

    def _box(self, text, fmt, c0=1, c1=LAST_COL, chars=None):
        chars = chars or int(150 * (c1 - c0 + 1) / 12)
        if c1 > c0:
            self.ws.merge_range(self.r, c0, self.r, c1, text, self.X[fmt])
        else:
            self.ws.write(self.r, c0, text, self.X[fmt])
        self.ws.set_row(self.r, 14 * _lines(text, chars) + 4)
        self.r += 1

    # ------------------------------------------------------------------ tutor section
    def sec(self, tag, title, note=None):
        """Start a mini-section (same tag and title as the slide)."""
        if self.s is None:
            ls = self.ls
            ls.has_tutor = True
            ls.banner("HOW THIS SHEET WORKS  ·  every mini-section = TUTOR block, then YOUR TURN",
                      "Work down the sheet one mini-section at a time, straight after the matching slide. TUTOR (blue band): "
                      "the tutor reads the note, shows the example table and does the numbered steps with the class in Excel. "
                      "YOUR TURN (gold band, right under it): students answer the questions for that mini-section in the white "
                      "cells; the Check column says ✓ Correct or ✗ Try again at once. A formula question always repeats the "
                      "worked example just above it with one thing changed. All answers and explanations are on the Solutions "
                      "sheet (last tab), not on this sheet.", TEAL)
            self.s = TSheet(self.k.xb, ls)
        if self.groups:
            self._flush(self.groups[-1])
            self.r += 1
        self.tag, self.title = tag, title
        self.s.band(tag, title)
        self.groups.append(dict(tag=tag, title=title, row=self.r - 1, items=[]))
        if note:
            self.say(note)
        return self

    def say(self, text):
        """Plain-English explanation (pale blue)."""
        self._box(text, "say")

    def key(self, text):
        """The one sentence to remember (gold)."""
        self._box("REMEMBER  ►  " + text, "key")

    def tip(self, text):
        self._box("TIP  ►  " + text, "tip")

    def warn(self, text):
        self._box("WATCH OUT  ►  " + text, "warn")

    def label(self, text):
        self.ws.merge_range(self.r, 1, self.r, LAST_COL, text, self.X["lab"])
        self.r += 1

    def points(self, items, label=None):
        if label:
            self.label(label)
        for it in items:
            self.ws.write(self.r, 1, "•", self.X["step_no"])
            self.ws.merge_range(self.r, 2, self.r, LAST_COL, it, self.X["step"])
            self.ws.set_row(self.r, 14 * _lines(it, 135) + 4)
            self.r += 1

    def steps(self, items, label="Step by step (do it together in Excel)"):
        self.label(label)
        for i, it in enumerate(items, 1):
            self.ws.write(self.r, 1, i, self.X["step_no"])
            self.ws.merge_range(self.r, 2, self.r, LAST_COL, it, self.X["step"])
            self.ws.set_row(self.r, 14 * _lines(it, 135) + 4)
            self.r += 1

    def grid(self, header, rows, spans=None, label=None, bold_first=True):
        """A simple bordered table (comparison, example). spans = grid columns per table column (sum <= 12)."""
        if label:
            self.label(label)
        n = len(header)
        if spans is None:
            base_, extra = divmod(12, n)
            spans = [base_ + (1 if j < extra else 0) for j in range(n)]
        assert sum(spans) <= 12, spans
        cols, c = [], 1
        for s in spans:
            cols.append((c, c + s - 1))
            c += s

        def put(r, j, v, fmt):
            c0, c1 = cols[j]
            if c1 > c0:
                self.ws.merge_range(r, c0, r, c1, "", fmt)
            if isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, bool):
                self.ws.write_number(r, c0, float(v), fmt)
            else:
                self.ws.write_string(r, c0, "" if v is None else str(v), fmt)

        for j, h in enumerate(header):
            put(self.r, j, h, self.X["hdr"])
        self.ws.set_row(self.r, 14 * max(_lines(str(h), 11 * spans[j]) for j, h in enumerate(header)) + 4)
        self.r += 1
        for row in rows:
            for j, v in enumerate(row):
                put(self.r, j, v, self.X["cellb" if (j == 0 and bold_first) else "cell"])
            self.ws.set_row(self.r, 14 * max(_lines(str(v), 11 * spans[j]) for j, v in enumerate(row)) + 4)
            self.r += 1
        self.r += 1

    def table(self, df, name, dataset, fmts=None, calc=None, total=None, label=None, hint=None):
        """A small official Excel table written on this sheet (registered so questions can point at it)."""
        if label:
            self.label(label)
        self.ws.write(self.r, 1, name, self.k.xb.F["h2"])
        self.r += 1
        t = self.s.table(df, name, fmts=fmts, calc=calc, total=total)
        top = xl_rowcol_to_cell(t.r0, t.c0)
        self.k.ds[name] = dict(kind="table", table=name, sheet=self.ls.name, cell=top, dataset=dataset,
                               book=self.k.b.filename, path=self.k.book_path, rows=len(df),
                               hint=hint or f"It is on this sheet in tutor block {self.tag}: scroll up to "
                                            f"cell {top}, or type {top} in the Name Box and press Enter.")
        self._use(name)
        self.tables[name] = T(t, self)
        return self.tables[name]

    def range(self, df, name, dataset, fmts=None, label=None, hint=None, note=None):
        """A plain block of cells (NOT an Excel table), e.g. the store range on the 1.8 Formulas & Functions sheet.
        `name` is only a key for questions; learners see the range address."""
        if label:
            self.label(label)
        ws, X = self.ws, self.X
        fmts = fmts or {}
        r0, c0 = self.r, 1
        for j, c in enumerate(df.columns):
            ws.write(r0, c0 + j, str(c), X["hdr"])
        for i, rec in enumerate(df.itertuples(index=False)):
            for j, v in enumerate(rec):
                kind = fmts.get(df.columns[j])
                fmt = self.k.b.nf(kind, border=1, border_color="#BBBBBB") if kind else X["cell"]
                v = _py(v)
                if v is None or (isinstance(v, float) and np.isnan(v)):
                    ws.write_blank(r0 + 1 + i, c0 + j, None, fmt)
                elif isinstance(v, str):
                    ws.write_string(r0 + 1 + i, c0 + j, v, fmt)
                elif hasattr(v, "isoformat"):
                    ws.write_datetime(r0 + 1 + i, c0 + j, pd.Timestamp(v).to_pydatetime(), fmt)
                else:
                    ws.write_number(r0 + 1 + i, c0 + j, v, fmt)
        top = xl_rowcol_to_cell(r0, c0)
        bot = xl_rowcol_to_cell(r0 + len(df), c0 + len(df.columns) - 1)
        self.r = r0 + len(df) + 2
        self.k.ds[name] = dict(kind="range", table=None, sheet=self.ls.name, cell=top, rng=f"{top}:{bot}", dataset=dataset,
                               book=self.k.b.filename, path=self.k.book_path, rows=len(df),
                               hint=hint or f"It is on this sheet in tutor block {self.tag}: type {top} in the "
                                            f"Name Box and press Enter.")
        self._use(name)
        from xlhelp import TRef
        t = T(TRef(name, self.ls.name, r0, c0, list(df.columns), len(df)), self)
        self.tables[name] = t
        return t

    def worked(self, rows, label="Worked example (the green cells are live formulas: click one to see it in the "
                                 "Formula Bar)"):
        """rows: (what we work out, formula / '(how it is read, e.g. status bar Sum)' / typed value, cached value, kind[, note]).
        Layout: label B:E, formula text F:H, result I:J, note K:M."""
        for r_ in rows:
            if isinstance(r_[1], str) and r_[1].startswith("="):
                self.k.fxseen.add(r_[1].replace("$", ""))
                if not self.k._inx:
                    self.k.fxbase.add(r_[1].replace("$", ""))
        self.label(label)
        ws, X = self.ws, self.X
        ws.merge_range(self.r, 1, self.r, 4, "What we work out", X["hdr"])
        ws.merge_range(self.r, 5, self.r, 7, "What we type", X["hdr"])
        ws.merge_range(self.r, 8, self.r, 9, "Result", X["hdr"])
        ws.merge_range(self.r, 10, self.r, 12, "What it tells us", X["hdr"])
        self.r += 1
        cells = []
        for row in rows:
            lab, fx, val, kind = row[:4]
            note = row[4] if len(row) > 4 else ""
            ws.merge_range(self.r, 1, self.r, 4, lab, X["cellb"])
            shown = fx if isinstance(fx, str) and fx.startswith(("=", "(")) else "(typed, no formula)"
            if is365(fx):
                note = (note + "  " if note else "") + "[Microsoft 365 / Excel 2024 only: Excel 2021 does not have this function, so the result is typed here.]"
            ws.merge_range(self.r, 5, self.r, 7, shown, X["code"])
            rf = self.k.b.nf(kind, bold=True, border=1, border_color="#2E7D32", bg_color=GREEN, text_wrap=True)
            ws.merge_range(self.r, 8, self.r, 9, "", rf)
            v = _py(val)
            if isinstance(fx, str) and fx.startswith("=") and not is365(fx):
                ws.write_formula(self.r, 8, fx, rf, v)
            elif isinstance(v, str):
                ws.write_string(self.r, 8, v, rf)
            else:
                ws.write_number(self.r, 8, v, rf)
            ws.merge_range(self.r, 10, self.r, 12, note, X["cell"])
            ws.set_row(self.r, 14 * max(_lines(lab, 50), _lines(str(fx), 34), _lines(note, 38)) + 4)
            cells.append(xl_rowcol_to_cell(self.r, 8))
            self.r += 1
        self.r += 1
        return cells

    def chart(self, *a, **kw):
        return self.s.chart(*a, **kw)

    def code(self, text, label=None):
        """Code (M, SQL, a raw text line) in a grey box: always literal text, never a live formula."""
        if label:
            self.label(label)
        lines = sum(max(1, math.ceil(len(x) / 150)) for x in text.split("\n"))
        self.ws.merge_range(self.r, 1, self.r, LAST_COL, text, self.X["code"])
        self.ws.set_row(self.r, min(409, 13 * lines + 6))
        self.r += 1

    def gap(self, n=1):
        self.r += n

    # ------------------------------------------------------------------ student items (written in render)
    def _add(self, item):
        if not self.groups:
            raise RuntimeError(f"{self.ls.name}: a question before the first sec()")
        if item.get("data"):
            self._use(item["data"])
        if item.get("formula"):
            self.k.fxseen.add(str(item["formula"]).replace("$", ""))
            if not self.k._inx:
                self.k.fxbase.add(str(item["formula"]).replace("$", ""))
        self.groups[-1]["items"].append(item)

    def mc(self, q, options, ans, why, data=None, hint=None, extra=None):
        assert ans in "ABCD"[:len(options)], (q, ans)
        self._add(dict(kind="mc", q=q, options=list(options), ans=ans, why=why, data=data, hint=hint, extra=extra))

    def tf(self, q, ans: bool, why, data=None, hint=None, extra=None):
        self._add(dict(kind="tf", q=q, ans=bool(ans), why=why, data=data, hint=hint, extra=extra))

    def yn(self, q, ans, why, data=None, hint=None, extra=None):
        assert ans in ("Yes", "No")
        self._add(dict(kind="yn", q=q, ans=ans, why=why, data=data, hint=hint, extra=extra))

    def pick(self, q, choices, ans, why, data=None, hint=None, extra=None):
        assert ans in choices, (q, ans)
        self._add(dict(kind="pick", q=q, choices=list(choices), ans=ans, why=why, data=data, hint=hint, extra=extra))

    def short(self, q, ans, why, alts=(), data=None, hint=None, extra=None):
        self._add(dict(kind="short", q=q, ans=str(ans), why=why, alts=tuple(alts), data=data, hint=hint, extra=extra))

    def num(self, q, value, why, fmt="int", formula=None, data=None, hint=None, extra=None, tol=None):
        """A number answer. formula = the live formula shown on the Solutions sheet (None = a typed / read value)."""
        assert not is365(formula), f"Not in Excel 2021 (Solutions formula): {formula}"
        self._add(dict(kind="num", q=q, value=_py(value), why=why, fmt=fmt, formula=formula, data=data, hint=hint,
                       extra=extra, tol=tol))

    def open(self, q, model, data=None, hint=None, extra=None):
        self._add(dict(kind="open", q=q, model=model, data=data, hint=hint, extra=extra))

    def do(self, rows, data=None, hint=None, extra=None):
        """A 'do it in Excel' checklist: rows = [(instruction, what you should see)]."""
        self._add(dict(kind="do", rows=list(rows), data=data, hint=hint, extra=extra))

    # ------------------------------------------------------------------ render the student section and solutions
    def _qtext(self, it):
        if it.get("data"):
            return it.get("q", ""), self.k.where(it["data"], it.get("hint"), it.get("extra"))
        tail = []
        if it.get("extra"):
            tail.append(it["extra"])
        if it.get("hint"):
            tail.append("Hint: " + it["hint"])
        return it.get("q", ""), "\n".join(tail)

    def _rich(self, r, q, ref, options=None):
        """Rewrite the question cell: question (and options) in normal text, the data reference in small blue italics."""
        L = self.ls.L
        body = q + ("\n" + "\n".join(f"{'ABCD'[i]}.  {o}" for i, o in enumerate(options)) if options else "")
        if ref:
            self.ws.write_rich_string(r, L["qt"][0], self.X["qtext"], body, self.X["ref"], "\n" + ref, self.X["q"])
        h = 13.5 * (_lines(body, L["qchars"]) + (_lines(ref, int(L["qchars"] * 1.15)) if ref else 0)) + 6
        self.ws.set_row(r, h)

    def _flush(self, g):
        """Write the YOUR TURN block of mini-section g right under its tutor block."""
        if g.get("done"):
            return
        g["done"] = True
        fn = self.k.extras.get(g["tag"])
        if fn:
            keep, self.tag = self.tag, g["tag"]
            self.k._inx = True
            fn(self, self.k)
            self.k._inx = False
            self.tag = keep              # more practice for this block: tutor content now, questions added to g
        if not g["items"]:
            return
        ls, ws, X = self.ls, self.ws, self.X
        ls.r = self.r + 1
        ws.write(ls.r, 1, "YOUR TURN", X["turn"])
        ws.merge_range(ls.r, 2, ls.r, ls.L["last"], f"{g['tag']}  {g['title']}   ·   answer in the white cells; the Check column "
                                                   f"marks you at once (answers: Solutions sheet)", X["sub"])
        ws.set_row(ls.r, 20)
        ls.r += 1
        ls._qhdr = False
        for it in g["items"]:
            self._emit(it, g["tag"])
        self.r = ls.r + 1

    def render(self):
        ls = self.ls
        if self.s is None:
            raise RuntimeError(f"{ls.name}: no tutor section")
        self._flush(self.groups[-1])
        ls.r = self.r + 1
        ls.set_refs([self._ref(k) for k in self.used if self.k.ds[k]["kind"] in ("table", "range")])
        files = [self.k.ds[k] for k in self.used if self.k.ds[k]["kind"] == "file"]
        if files:
            fold = sorted({d["folder"] for d in files})
            ls.files_folder = (f"Folder {', '.join(fold)} next to this workbook. It holds: "
                               + ", ".join(sorted({d['file'] for d in files})))

    def _ref(self, key):
        d = self.k.ds[key]
        return Ref(d["book"], d["sheet"], d["table"] or f"range {d['rng']}", d["dataset"])

    def _emit(self, it, tag):
        ls, kind = self.ls, it["kind"]
        how = it.get("why") or ""
        q, ref = self._qtext(it)
        full = q + ("\n" + ref if ref else "")
        n0 = len(ls.b.sol_rows)
        if kind == "mc":
            ls.mc(full, it["options"], it["ans"], how)
            self._rich(ls.r - 1, q, ref, it["options"])
        elif kind == "tf":
            ls.tf(full, it["ans"], how)
            self._rich(ls.r - 1, q, ref)
        elif kind == "yn":
            ls.yn(full, it["ans"], how)
            self._rich(ls.r - 1, q, ref)
        elif kind == "pick":
            ls.pick(full + "\n(Choose: " + " / ".join(it["choices"]) + ")", it["choices"], it["ans"], how)
            self._rich(ls.r - 1, q + "\n(Choose: " + " / ".join(it["choices"]) + ")", ref)
        elif kind == "short":
            ls.short(full, it["ans"], how, alts=it["alts"])
            self._rich(ls.r - 1, q, ref)
        elif kind == "open":
            ls.open(full, it["model"])
            self._rich(ls.r - 1, q, ref)
        elif kind == "num":
            fx = qualify(it["formula"], ls.name) if it.get("formula") else None
            ls.num(full, fx, it["value"], how, fmt=it["fmt"], tol=it.get("tol"))
            self._rich(ls.r - 1, q, ref)
        elif kind == "do":
            self._checklist(it, tag, ref)
            return
        for row in ls.b.sol_rows[n0:]:
            row["qtext"] = q
            row["tag"] = tag

    def _checklist(self, it, tag, ref):
        ls, ws, F, X = self.ls, self.ws, self.ls.b.F, self.X
        if ref:
            ws.merge_range(ls.r, 1, ls.r, ls.L["last"], "Data for this checklist:\n" + ref, X["see"])
            ws.set_row(ls.r, 13.5 * (_lines(ref, 140) + 1) + 4)
            ls.r += 1
        ws.write(ls.r, 1, "Q", F["hdr"])
        ws.merge_range(ls.r, 2, ls.r, 7, "Do this in Excel", F["hdr"])
        ws.write(ls.r, 8, "Done?", F["hdr"])
        ws.merge_range(ls.r, 9, ls.r, ls.L["last"], "What you should see", F["hdr"])
        ls.r += 1
        for ins, see in it["rows"]:
            ls.n += 1
            ws.write(ls.r, 1, f"Q{ls.n}", F["qno"])
            ws.merge_range(ls.r, 2, ls.r, 7, ins, X["q"])
            ws.write_blank(ls.r, 8, None, X["in"])
            ws.data_validation(ls.r, 8, ls.r, 8, {"validate": "list", "source": ["Done", "Not yet"]})
            ws.merge_range(ls.r, 9, ls.r, ls.L["last"], see, X["see"])
            ws.set_row(ls.r, 14 * max(_lines(ins, 80), _lines(see, 58)) + 4)
            ls.table_row_sol(ls.r, ins, "Done: " + see, f"Follow the steps of tutor block {tag} on this sheet.", kind="check")
            ls.b.sol_rows[-1]["tag"] = tag
            ls.r += 1
        ls._qhdr = False


class T:
    """A table written on a module sheet: cell addresses for steps and questions."""

    def __init__(self, tref, mod):
        self.t, self.m = tref, mod
        self.name = tref.name

    def cell(self, i, col, absolute=False):
        """Address of row i (0 = first data row) in column col, e.g. 'F27'."""
        return self.t.cell(i, col, absolute)

    def rng(self, col, absolute=False):
        return self.t.rng(col, absolute)

    def ref(self, col):
        return self.t.ref(col)

    @property
    def header_row(self):
        return self.t.r0 + 1        # 1-based Excel row of the header

    @property
    def first_row(self):
        return self.t.r0 + 2

    @property
    def last_row(self):
        return self.t.r0 + 1 + self.t.n

    def colletter(self, col):
        from xlsxwriter.utility import xl_col_to_name
        return xl_col_to_name(self.t.ci(col))
