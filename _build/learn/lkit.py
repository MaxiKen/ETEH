"""Learner workbook kit (Edition 3.1): one simple, consistent layout for every weekly workbook.

Every workbook built with this kit has the same tabs, in this order:

    Start_Here     how to use the workbook, the naming standard, and a map of every sheet (with links)
    <module>       one sheet per slide module, in teaching order, e.g. "1.1 Intro to Analytics"
                   top:    what you learned in the module, and the exact data the sheet uses
                           (File › Sheet › Table, or the folder that holds a linked file)
                   middle: an optional short worked example
                   bottom: questions (multiple choice, yes/no, true/false, short answer, number)
    Data_<Name>    one Excel table per sheet, starting in A1; the table is called t<Name>
    Solutions      every answer, with a one-line "how to get it"

Questions only use what the slides have taught up to and including that module; the content files
(learn/w1.py ...) are written in teaching order and say which module they belong to.

Answer checking
    The learner types (or picks from a drop-down) in column E; column F shows "✓ Correct" or "✗ Try again".
    Number answers are compared with the live formula on the Solutions sheet; letters / words are
    compared with the accepted answers written into the check formula.
"""
from __future__ import annotations

import math
import re
from pathlib import Path

import numpy as np
import pandas as pd
import xlsxwriter
import xlsafe  # noqa: F401,E402  (Excel-safe number formats)
from xlsxwriter.utility import xl_rowcol_to_cell

NAVY, TEAL, GOLD, PALE, GREEN, GREY = "#0B2545", "#13807A", "#E0A526", "#EEF4F8", "#E8F5E9", "#F2F2F2"
NUM = {"naira": "₦#,##0", "naira2": "₦#,##0.00", "int": "#,##0", "dec1": "#,##0.0", "dec2": "#,##0.00",
       "dec3": "0.000", "dec4": "0.0000", "pct": "0.0%", "pct0": "0%", "pct2": "0.00%", "date": "yyyy-mm-dd", "gen": "General",
       "text": "@", "nairam": '₦#,##0.0,,"m"', "mon": "mmm yyyy"}
TYPE_LABEL = {"mc": "Multiple choice", "yn": "Yes / No", "tf": "True / False", "short": "Short answer", "pick": "Choose from a list",
              "num": "Number", "do": "Do it in Excel", "open": "Written answer", "table": "Practice table",
              "check": "Do it in Excel (checklist)"}
DIRECT = {"mc": "Pick A, B, C or D", "yn": "Pick Yes or No", "tf": "Pick True or False",
          "short": "Type a word or phrase", "pick": "Pick from the list", "num": "Type the number", "do": "Do it, then type the result",
          "open": "Write a sentence or two"}
UNCHECKED = ("open", "table", "check")      # kinds without an automatic ✓ check (selftest skips them)

# Column layout of a module sheet.  "classic" = assignments (narrow, question-only sheets);
# "tutor" = Section Examples: a 12-column grid (B:M) that holds the tutor section's tables and the student questions.
LAYOUTS = {
    "classic": dict(widths={"A": 2, "B": 7, "C": 74, "D": 15, "E": 22, "F": 16}, q=1, qt=(2, 2), ty=3, ans=(4, 4), chk=(5, 5),
                    last=5, qchars=82, ichars=120, ex_lab=(2, 2), ex_ft=(3, 4), ex_res=5, labchars=70, ftchars=34),
    "tutor": dict(widths={"A": 2, **{c: 13.5 for c in "BCDEFGHIJKLM"}}, q=1, qt=(2, 6), ty=7, ans=(8, 8), chk=(9, 12),
                  last=12, qchars=74, ichars=150, ex_lab=(2, 5), ex_ft=(6, 9), ex_res=10, labchars=58, ftchars=58),
}

BRAND = "ETEH Ltd  ·  Eaglet2EagleHub Limited  ·  Four-Week Excel Data Analytics Bootcamp"


def _lines(text, chars):
    return sum(max(1, math.ceil(len(p) / chars)) for p in str(text).split("\n"))


def _py(v):
    if v is None or v is pd.NaT:
        return None
    if isinstance(v, float) and np.isnan(v):
        return None
    if isinstance(v, np.integer):
        return int(v)
    if isinstance(v, np.floating):
        return None if np.isnan(v) else float(v)
    if isinstance(v, (pd.Timestamp, np.datetime64)):
        return pd.Timestamp(v).to_pydatetime()
    return v


def _q(s: str) -> str:
    return s.replace('"', '""')


class Ref:
    """Where a question's data lives: shown at the top of the sheet and in Start_Here."""

    def __init__(self, file, sheet=None, table=None, note=""):
        self.file, self.sheet, self.table, self.note = file, sheet, table, note

    def text(self):
        parts = [f"File: {self.file}"]
        if self.sheet:
            parts.append(f"Sheet: {self.sheet}")
        if self.table:
            parts.append(f"Range: {self.table[6:]} (plain range)" if self.table.startswith("range ") else f"Table: {self.table}")
        s = "  ›  ".join(parts)
        return s + (f"   ({self.note})" if self.note else "")


class LBook:
    def __init__(self, path, filename, week_no, week_title, title_suffix="Section Examples", assignment=False,
                 with_solutions=True, intro=None, week_label=None, files_home=None, layout="classic"):
        self.path, self.filename, self.week_no, self.week_title = path, filename, week_no, week_title
        self.week_label = week_label or f"Week {week_no}"
        self.files_home = files_home        # answer keys point at the students' copy instead of copying the files again
        self.layout = layout
        self._xb = None                     # xlhelp Book sharing this workbook (tutor sections), made on first use
        self.assignment = assignment
        self.with_solutions = with_solutions
        self.intro = intro
        self.title_suffix = title_suffix
        self.wb = xlsxwriter.Workbook(str(path), {"use_future_functions": True, "nan_inf_to_errors": True,
                                                  "default_date_format": "yyyy-mm-dd", "strings_to_formulas": False,
                                                  "strings_to_numbers": False, "strings_to_urls": False})
        self.wb.set_properties({"title": f"ETEH {self.week_label} - {title_suffix}", "author": "ETEH Ltd - Eaglet2EagleHub Limited",
                                "company": "ETEH Ltd", "subject": week_title,
                                "comments": "Generated by _build/learn scripts; all data is training data."})
        f = self.wb.add_format
        base = {"font_name": "Calibri", "font_size": 10, "valign": "top"}
        self.base = base
        self.F = {
            "brand": f({**base, "italic": True, "font_color": "#555555"}),
            "title": f({**base, "bold": True, "font_size": 16, "font_color": NAVY}),
            "sub": f({**base, "bold": True, "font_size": 11, "font_color": TEAL}),
            "h2": f({**base, "bold": True, "font_size": 11, "font_color": "white", "bg_color": NAVY, "valign": "vcenter"}),
            "part": f({**base, "bold": True, "font_size": 11, "font_color": TEAL, "bottom": 1, "bottom_color": TEAL}),
            "lab": f({**base, "bold": True, "text_wrap": True, "bg_color": PALE, "border": 1, "border_color": "#C9D6E2"}),
            "info": f({**base, "text_wrap": True, "bg_color": PALE, "border": 1, "border_color": "#C9D6E2"}),
            "data": f({**base, "text_wrap": True, "bold": True, "font_color": "#0B5394", "bg_color": "#FFF8E1",
                       "border": 1, "border_color": GOLD}),
            "hdr": f({**base, "bold": True, "font_color": "white", "bg_color": TEAL, "border": 1, "text_wrap": True,
                      "valign": "vcenter"}),
            "qno": f({**base, "bold": True, "font_color": NAVY, "bg_color": GOLD, "align": "center", "border": 1}),
            "q": f({**base, "text_wrap": True, "border": 1, "border_color": "#BBBBBB"}),
            "type": f({**base, "text_wrap": True, "italic": True, "font_color": "#555555", "border": 1, "border_color": "#BBBBBB"}),
            "in": f({**base, "bg_color": "#FFFFFF", "border": 2, "border_color": GOLD, "text_wrap": True}),
            "chk": f({**base, "bold": True, "font_color": "#1B5E20", "text_wrap": True, "border": 1, "border_color": "#BBBBBB"}),
            "cell": f({**base, "text_wrap": True, "border": 1, "border_color": "#BBBBBB"}),
            "code": f({"font_name": "Consolas", "font_size": 9, "text_wrap": True, "valign": "top", "bg_color": GREY,
                       "border": 1, "border_color": "#BBBBBB", "font_color": "#0B5394"}),
            "link": f({**base, "font_color": "blue", "underline": 1}),
            "linkb": f({**base, "font_color": "blue", "underline": 1, "border": 1, "border_color": "#BBBBBB"}),
            "note": f({**base, "italic": True, "text_wrap": True, "font_color": "#555555"}),
            "marks": f({**base, "align": "center", "border": 1, "border_color": "#BBBBBB"}),
        }
        self._nf = {}
        self.modules: list[LSheet] = []
        self.datas: list[dict] = []
        self.sol_rows: list[dict] = []           # filled by LSheet questions
        self.tables: dict[str, str] = {}          # table -> sheet
        self.copy_jobs: list = []                 # (folder name, [source paths])
        self.start = self.wb.add_worksheet("Start_Here")
        self._sol_ws = None

    def nf(self, kind, **extra):
        key = (kind, tuple(sorted(extra.items())))
        if key not in self._nf:
            p = {**self.base, "num_format": NUM.get(kind, kind)}
            p.update(extra)
            self._nf[key] = self.wb.add_format(p)
        return self._nf[key]

    # ------------------------------------------------------------------ sheets
    def _compact_refs(self, refs):
        """Start_Here map: one line per file › sheet, tables listed once (keeps the row short; Excel rows max 409 pt)."""
        groups = {}
        for x in refs:
            if getattr(x, "table", None):
                groups.setdefault((x.file, x.sheet), []).append(x.table)
            else:
                groups.setdefault((x.file, x.sheet), [])
        out = []
        for (f, sh), tabs in groups.items():
            where = sh if f == self.filename else f"{f} › {sh}" if sh else f
            out.append(f"{where}: {', '.join(dict.fromkeys(tabs))}" if tabs else where)
        return "\n".join(out)

    def module(self, code, sheet, title, learned, refs=(), files_folder=None):
        s = LSheet(self, code, sheet, title, learned, refs, files_folder)
        self.modules.append(s)
        return s

    def data(self, name, df, desc, fmts=None, widths=None, used_in="", calc=None, sheet=None, table=None):
        """Sheet Data_<name> holding table t<name> in A1 (sheet / table override the default names)."""
        sheet, table = sheet or f"Data_{name}", table or f"t{name}"
        assert len(sheet) <= 31 and table not in self.tables
        ws = self.wb.add_worksheet(sheet)
        fmts = fmts or {}
        cols = []
        for c in df.columns:
            kind = fmts.get(c)
            if kind is None:
                if pd.api.types.is_datetime64_any_dtype(df[c]):
                    kind = "date"
                elif pd.api.types.is_float_dtype(df[c]):
                    kind = "dec2"
                elif pd.api.types.is_integer_dtype(df[c]):
                    kind = "int" if df[c].abs().max() > 9999 else "gen"
            spec = {"header": str(c)}
            if kind:
                spec["format"] = self.nf(kind)
            cols.append(spec)
        calc = calc or {}
        for c, (fx, kind, _cached) in calc.items():
            cols.append({"header": c, "formula": fx, "format": self.nf(kind)})
        rows = [[_py(v) for v in rec] for rec in df.itertuples(index=False)]
        ws.add_table(0, 0, max(len(df), 1), len(cols) - 1,
                     {"name": table, "style": "Table Style Medium 2", "columns": cols, "data": rows})
        from xlsxwriter.worksheet import Worksheet as _W
        for k, (c, (fx, kind, cached)) in enumerate(calc.items()):
            j = len(df.columns) + k
            for i, v in enumerate(cached):
                ws.write_formula(1 + i, j, "=" + _W._prepare_table_formula(fx.lstrip("=")), self.nf(kind), _py(v))
            ws.set_column(j, j, max(len(c) + 3, 11))
        for j, c in enumerate(df.columns):
            w = (widths or {}).get(c) or min(max(len(str(c)) + 3, int(df[c].map(lambda v: len(str(v)) if v is not None else 0).quantile(0.9)) + 2), 40)
            ws.set_column(j, j, w)
        ws.freeze_panes(1, 0)
        self.tables[table] = sheet
        if self._xb is not None:
            self._xb.tables.add(table)
        self.datas.append(dict(sheet=sheet, table=table, rows=len(df), desc=desc, used_in=used_in,
                               cols=", ".join(map(str, df.columns))))
        return Ref(self.filename, sheet, table)

    def ref(self, table, note=""):
        return Ref(self.filename, self.tables[table], table, note)

    @property
    def xb(self):
        """An xlhelp Book on this same workbook: the tutor sections use its formats and Sheet helpers."""
        if self._xb is None:
            import xlhelp
            self._xb = xlhelp.Book(None, f"ETEH {self.week_label} - {self.title_suffix}", self.week_title, wb=self.wb)
            self._xb.tables = set(self.tables)          # table names must stay unique across the whole workbook
            self._xb.lbook = self
        return self._xb

    # ------------------------------------------------------------------ build
    def close(self):
        for m in self.modules:
            m.finish()
        if self.with_solutions:
            self._solutions()
        self._start()
        self.start.activate()
        self.wb.close()
        self._sidecar()
        self._copy()

    def _copy(self):
        import shutil
        base = Path(self.path).parent
        for folder, files in self.copy_jobs:
            dest = base / folder
            dest.mkdir(parents=True, exist_ok=True)
            for f in files:
                if f.is_dir():
                    shutil.copytree(f, dest / f.name, dirs_exist_ok=True)
                else:
                    shutil.copy2(f, dest / f.name)

    def _sidecar(self):
        """Answer map for the self-test (_build/learn/selftest.py); kept in the git-ignored stage folder."""
        import json
        from common import STAGE
        STAGE.mkdir(parents=True, exist_ok=True)
        out = [dict(sheet=r["sheet"], cell=r["cell"], check=r.get("check"), kind=r["kind"], answer=(r["value"] if r["kind"] == "num" else
                    (r["answer"].split(".")[0] if r["kind"] == "mc" else r["answer"])), fmt=r["fmt"],
                    dynamic=bool(r.get("dynamic") and r.get("formula"))) for r in self.sol_rows if r["kind"] not in UNCHECKED]
        (STAGE / (Path(self.path).stem + ".answers.json")).write_text(json.dumps(out, default=str, indent=0))

    def _solutions(self):
        ws = self.wb.add_worksheet("Solutions")
        self._sol_ws = ws
        ws.hide_gridlines(1)                                 # gridlines on screen (not on the printed page), as in a new Excel file
        F = self.F
        ws.set_column("A:A", 2)
        ws.set_column("B:B", 10)
        ws.set_column("C:C", 6)
        ws.set_column("D:D", 58)
        ws.set_column("E:E", 26)
        ws.set_column("F:F", 62)
        ws.write_url("B1", "internal:'Start_Here'!A1", F["link"], "◄ Start_Here")
        ws.write("B2", f"{self.week_label} · Solutions" + (" (answer key)" if self.assignment else ""), F["title"])
        ws.merge_range("B3:F3", "Try each question first, then come here to check your reasoning. Number answers are live "
                       "formulas on the workbook's own tables, so you can click them and see exactly how they were worked out.",
                       F["note"])
        ws.set_row(2, 28)
        v4 = getattr(self, "v4", False)
        hdr = ["Sheet", "Q", "Question", "Answer", "How to get it"]
        if v4:
            hdr = ["Block", "Q", "Question", "Answer", "How to get it", "Accepted (Check column)"]
            ws.set_column("G:G", 22)
        order = {m.name: i for i, m in enumerate(self.modules)}
        self.sol_rows.sort(key=lambda x: (order.get(x["sheet"], 999), int(x["qid"][1:])))     # practice rows are added at close
        r = 4
        last_sheet = None
        for row in self.sol_rows:
            if row["sheet"] != last_sheet:
                r += 1 if last_sheet else 0
                ws.merge_range(r, 1, r, 6 if v4 else 5, f"{row['code']}  {row['title']}", F["h2"])
                ws.set_row(r, 18)
                r += 1
                for j, h in enumerate(hdr):
                    ws.write(r, 1 + j, h, F["hdr"])
                r += 1
                last_sheet = row["sheet"]
            ws.write_url(r, 1, f"internal:'{row['sheet']}'!{row['cell']}", F["linkb"],
                         (row.get("tag") or row["code"]) if v4 else row["code"])
            if v4 and row.get("accept"):
                ws.write_string(r, 6, "|" + "|".join(a.strip().lower() for a in row["accept"]) + "|", F["cell"])
                row["acc_cell"] = xl_rowcol_to_cell(r, 6, row_abs=True, col_abs=True)
            ws.write(r, 2, row["qid"], F["qno"])
            ws.write(r, 3, row["qtext"], F["cell"])
            if row["formula"]:
                fx = row["formula"]
                fmt = self.nf(row["fmt"], bold=True, border=1, border_color="#2E7D32", bg_color=GREEN)
                if row.get("dynamic"):
                    ws.write_dynamic_array_formula(r, 4, r, 4, fx, fmt, row["value"])
                else:
                    ws.write_formula(r, 4, fx, fmt, row["value"])
            else:
                ws.write(r, 4, row["answer"], self.nf("gen", bold=True, border=1, border_color="#2E7D32",
                                                      bg_color=GREEN, text_wrap=True))
            ws.write(r, 5, row["how"], F["cell"])
            row["sol_cell"] = xl_rowcol_to_cell(r, 4, row_abs=True, col_abs=True)
            h = max(_lines(row["qtext"], 62), _lines(row["how"], 66), _lines(str(row["answer"]), 28))
            ws.set_row(r, 13.5 * h + 3)
            r += 1
        ws.freeze_panes(5, 0)
        # now that solution cells are known, write numeric checks
        for row in self.sol_rows:
            if row["kind"] == "num":
                row["sheet_obj"].write_num_check(row)
            elif row.get("acc_cell"):
                row["sheet_obj"].write_lit_check(row)

    def _start(self):
        ws = self.start
        F = self.F
        ws.hide_gridlines(1)                                 # gridlines on screen (not on the printed page), as in a new Excel file
        ws.set_column("A:A", 2)
        ws.set_column("B:B", 26)
        ws.set_column("C:C", 44)
        ws.set_column("D:D", 40)
        ws.set_column("E:E", 12)
        ws.set_column("F:F", 52)
        ws.write("B1", BRAND, F["brand"])
        ws.write("B2", f"{self.week_label} · {self.title_suffix}", F["title"])
        ws.write("B3", self.week_title, F["sub"])
        r = 4
        how = self.intro or default_intro(self)
        ws.merge_range(r, 1, r, 5, "How to use this workbook", F["h2"]); r += 1
        for i, line in enumerate(how, 1):
            ws.write(r, 1, f"Step {i}", F["lab"])
            ws.merge_range(r, 2, r, 5, line, F["info"])
            ws.set_row(r, 13.5 * _lines(line, 140) + 3)
            r += 1
        r += 1
        ws.merge_range(r, 1, r, 5, "Sheets in teaching order (click a name to open it)", F["h2"]); r += 1
        for j, h in enumerate(["Sheet", "Task" if self.title_suffix.startswith("Assignment") else "Module", "Data this sheet uses (Sheet: tables)", "Questions",
                               "Question types"]):
            ws.write(r, 1 + j, h, F["hdr"])
        r += 1
        for m in self.modules:
            ws.write_url(r, 1, f"internal:'{m.name}'!A1", F["linkb"], m.name)
            ws.write(r, 2, f"{m.code}  {m.title}", F["cell"])
            data = self._compact_refs(m.refs) if m.refs else ("" if m.files_folder else "No data: answer from the slides")
            if m.files_folder:
                data = (data + "\n" if data else "") + "Files: " + m.files_folder.split(",")[0].replace("Folder ", "")
            ws.write(r, 3, data, F["cell"])
            ws.write(r, 4, m.nq, F["marks"])
            ws.write(r, 5, ", ".join(TYPE_LABEL[k] for k in m.kinds_order()), F["cell"])
            ws.set_row(r, 13.5 * max(_lines(data, 46), _lines(m.title, 40)) + 3)
            r += 1
        if self.datas:
            r += 1
            ws.merge_range(r, 1, r, 5, "Data sheets in this workbook", F["h2"]); r += 1
            ws.merge_range(r, 1, r, 5, "Naming standard used in every ETEH workbook: sheet Data_<Name> holds exactly one "
                           "Excel table called t<Name>, starting in cell A1 (one header row, then one row per record). "
                           "A two-digit suffix is the year the table covers, e.g. tStores25 = financial year 2025. "
                           "Use the data sheets as read-only raw data; practise on a copy (right-click the tab › Move or Copy).",
                           F["info"])
            ws.set_row(r, 42); r += 1
            for j, h in enumerate(["Sheet", "Table", "What one row is", "Rows", "Used in"]):
                ws.write(r, 1 + j, h, F["hdr"])
            r += 1
            for d in self.datas:
                ws.write_url(r, 1, f"internal:'{d['sheet']}'!A1", F["linkb"], d["sheet"])
                ws.write(r, 2, d["table"], F["cell"])
                ws.write(r, 3, d["desc"], F["cell"])
                ws.write(r, 4, d["rows"], self.nf("int", border=1, border_color="#BBBBBB", align="center"))
                ws.write(r, 5, d["used_in"], F["cell"])
                ws.set_row(r, 13.5 * _lines(d["desc"], 40) + 3)
                r += 1
        if self.with_solutions:
            r += 1
            ws.write_url(r, 1, "internal:'Solutions'!A1", F["linkb"], "Solutions")
            ws.merge_range(r, 2, r, 5, "Every answer in this workbook, with a one-line explanation. Try the question first.",
                           F["cell"])
        ws.set_landscape()
        ws.fit_to_pages(1, 0)


def _cl(b, key):
    return "ABCDEFGHIJKLM"[LAYOUTS[b.layout][key][0]]


def default_intro(b):
    lines = []
    if getattr(b, "v4", False):
        lines.append("Every module sheet has three parts. TUTOR SECTION (top): one block per mini-section of the slides, "
                     "with notes, small tables and step-by-step worked examples. STUDENT SECTION (below): questions for each "
                     "block, in the same order; a formula question always repeats a worked example from the block with the "
                     "same number. SOLUTIONS (bottom of the sheet): every answer with a short explanation.")
    elif b.layout == "tutor":
        lines.append("Every module sheet has two parts. TUTOR SECTION (top): notes, small tables and step-by-step worked "
                     "examples for every mini-section of the module; your tutor teaches the slides with it. STUDENT SECTION "
                     "(below): questions, then practice tables you solve in class by following the tutor's examples.")
    lines += [f"Work through the sheets in order. Open sheet {b.modules[0].code if b.modules else ''} after the matching "
             "module in the slides, and so on: each sheet only asks about what has been taught up to that module.",
             "The gold box at the top of every sheet tells you exactly which data to use: the File, the Sheet and the "
             "Table. 'No data' means the questions are answered from the slides.",
             f"Answer in the white cell with the gold border (column {_cl(b, 'ans')}). Multiple choice, Yes/No and True/False have a "
             "drop-down list. Short answers are one word or phrase. Number answers: type the number only (no ₦ sign "
             "needed); percentages can be typed as 25% or 0.25.",
             f"Column {_cl(b, 'chk')} tells you straight away: ✓ Correct or ✗ Try again.",
             ]
    if b.with_solutions:
        lines.append("Stuck? Each module sheet ends with its own SOLUTIONS block, and the Solutions sheet (last tab) "
                     "collects every answer in the workbook." if getattr(b, "v4", False) else
                     "Stuck? The Solutions sheet (last tab) has every answer and a short explanation of how to get it.")
    return lines


class LSheet:
    def __init__(self, book: LBook, code, name, title, learned, refs, files_folder):
        assert len(name) <= 31, name
        self.b, self.code, self.name, self.title = book, code, name, title
        self.refs = list(refs)
        self.files_folder = files_folder
        self.ws = book.wb.add_worksheet(name)
        self.n = 0
        self.kinds = []
        self.L = LAYOUTS[book.layout]
        self.practice = []          # deferred student practice from the tutor section (replayed in finish)
        self.tutor_obj = None
        self.has_tutor = False
        ws, F, L = self.ws, book.F, self.L
        ws.hide_gridlines(1)                                 # gridlines on screen (not on the printed page), as in a new Excel file
        for c, w in L["widths"].items():
            ws.set_column(f"{c}:{c}", w)
        ws.write_url("B1", "internal:'Start_Here'!A1", F["link"], "◄ Start_Here")
        if book.with_solutions:
            ws.write_url(0, L["ans"][0], "internal:'Solutions'!A1", F["link"], "Solutions ►")
        kind = "Task" if book.title_suffix.startswith("Assignment") else "Module"
        ws.write("B2", f"{kind} {code}  ·  {title}", F["title"])
        self.learned = learned
        self.r = 6          # rows 3-5 are written in finish(): You learned / Data to use / Files folder

    def link_files(self, files, folder=None):
        """Copy external files next to the workbook in Ex<code>_Files and list them in the gold box.
        files: list of source paths (a folder is copied whole). Returns the folder name."""
        folder = folder or f"Module_{self.code}_Files"
        names = ", ".join(Path(f).name + (" (a folder of files)" if Path(f).is_dir() else "") for f in files)
        if self.b.files_home is None:
            self.b.copy_jobs.append((folder, [Path(f) for f in files]))
            where = f"next to this workbook in the {Path(self.b.path).parent.name} folder"
        else:
            where = f"in {self.b.files_home}"
        self.files_folder = f"Folder {folder}, {where}. It holds: {names}"
        return folder

    def set_refs(self, refs, files_folder=None):
        self.refs = list(refs)
        if files_folder:
            self.files_folder = files_folder

    def _header(self):
        keep = self.r
        self.r = 2
        self.info("You learned", self.learned)
        if self.refs:
            self.info("Data to use", "\n".join(x.text() for x in self.refs), fmt="data")
        else:
            self.info("Data to use", "No data needed: answer from what you learned in the slides.", fmt="data")
        if self.files_folder:
            self.info("Files folder", self.files_folder, fmt="data")
        self.r = keep

    # ------------------------------------------------------------------ layout helpers
    def _m(self, r, c0, c1, val, fmt):
        if c1 > c0:
            self.ws.merge_range(r, c0, r, c1, val, fmt)
        else:
            self.ws.write(r, c0, val, fmt)

    def info(self, label, text, fmt="info"):
        ws, F = self.ws, self.b.F
        ws.write(self.r, 1, label, F["lab"])
        self._m(self.r, 2, self.L["last"], text, F[fmt])
        ws.set_row(self.r, 13.5 * _lines(text, self.L["ichars"]) + 4)
        self.r += 1

    def part(self, title):
        self._m(self.r, 1, self.L["last"], title, self.b.F["h2"])
        self.ws.set_row(self.r, 18)
        self.r += 1
        self._qhdr = False

    def banner(self, title, text, color):
        """Section banner (TUTOR SECTION / STUDENT SECTION) across the whole sheet."""
        f = self.b.wb.add_format({**self.b.base, "bold": True, "font_size": 13, "font_color": "white", "bg_color": color,
                                  "valign": "vcenter"})
        self.r += 1
        self._m(self.r, 1, self.L["last"], title, f)
        self.ws.set_row(self.r, 24)
        self.r += 1
        self._m(self.r, 1, self.L["last"], text, self.b.F["info"])
        self.ws.set_row(self.r, 13.5 * _lines(text, self.L["ichars"]) + 4)
        self.r += 2
        self._qhdr = False

    def note(self, text):
        self._m(self.r, 1, self.L["last"], text, self.b.F["note"])
        self.ws.set_row(self.r, 13.5 * _lines(text, self.L["ichars"] - 5) + 3)
        self.r += 1

    def example(self, title, steps, rows=()):
        """A short worked example: numbered steps, then (label, formula text, live formula, cached value, fmt) rows."""
        F, ws, L = self.b.F, self.ws, self.L
        self.part("Worked example: " + title)
        for i, s in enumerate(steps, 1):
            ws.write(self.r, 1, i, F["qno"])
            self._m(self.r, 2, L["last"], s, F["cell"])
            ws.set_row(self.r, 13.5 * _lines(s, L["ichars"]) + 3)
            self.r += 1
        if rows:
            ws.write(self.r, 1, "", F["hdr"])
            self._m(self.r, *L["ex_lab"], "What we work out", F["hdr"])
            self._m(self.r, *L["ex_ft"], "Formula typed", F["hdr"])
            self._m(self.r, L["ex_res"], L["last"], "Result", F["hdr"])
            self.r += 1
            for lab, ftext, fx, val, fmt in rows:
                ws.write(self.r, 1, "", F["cell"])
                self._m(self.r, *L["ex_lab"], lab, F["cell"])
                self._m(self.r, *L["ex_ft"], ftext, F["code"])
                rf = self.b.nf(fmt, bold=True, border=1, border_color="#2E7D32", bg_color=GREEN)
                if L["last"] > L["ex_res"]:
                    ws.merge_range(self.r, L["ex_res"], self.r, L["last"], "", rf)
                if fx is None:
                    ws.write(self.r, L["ex_res"], val, rf)
                else:
                    ws.write_formula(self.r, L["ex_res"], fx, rf, val)
                ws.set_row(self.r, 13.5 * max(_lines(lab, L["labchars"]), _lines(ftext, L["ftchars"])) + 3)
                self.r += 1
        self.r += 1

    def _qheader(self):
        F, L = self.b.F, self.L
        last = "Check" if self.b.with_solutions else "Marks"
        self.ws.write(self.r, L["q"], "Q", F["hdr"])
        self._m(self.r, *L["qt"], "Question", F["hdr"])
        self.ws.write(self.r, L["ty"], "Type", F["hdr"])
        self._m(self.r, *L["ans"], "Your answer", F["hdr"])
        self._m(self.r, *L["chk"], last, F["hdr"])
        self.r += 1
        self._qhdr = True

    def _row(self, kind, text, options=None):
        if not getattr(self, "_qhdr", False):
            self._qheader()
        self.n += 1
        self.kinds.append(kind)
        F, ws, r, L = self.b.F, self.ws, self.r, self.L
        full = text
        if options:
            full = text + "\n" + "\n".join(f"{'ABCD'[i]}.  {o}" for i, o in enumerate(options))
        ws.write(r, L["q"], f"Q{self.n}", F["qno"])
        self._m(r, *L["qt"], full, F["q"])
        ws.write(r, L["ty"], DIRECT[kind], F["type"])
        mk = 2 if kind in ("num", "do") else 1
        self.marks = getattr(self, "marks", 0) + mk
        if L["chk"][1] > L["chk"][0] and kind != "open":
            ws.merge_range(r, L["chk"][0], r, L["chk"][1], "", F["chk"])
        if not self.b.with_solutions:
            ws.write(r, L["chk"][0], mk, F["marks"])
        ws.set_row(r, 13.5 * _lines(full, L["qchars"]) + 4)
        self.r += 1
        return r, full

    @property
    def acol(self):
        return self.L["ans"][0]

    def _sol(self, kind, r, qtext, answer, how, formula=None, value=None, fmt="gen", tol=None, dynamic=False):
        self.b.sol_rows.append(dict(sheet=self.name, code=self.code, title=self.title, qid=f"Q{self.n}", qtext=qtext,
                                    answer=answer, how=how, formula=formula, value=value, fmt=fmt, kind=kind, row=r,
                                    cell=xl_rowcol_to_cell(r, self.acol), check=xl_rowcol_to_cell(r, self.L["chk"][0]),
                                    tol=tol, sheet_obj=self, dynamic=dynamic, accept=self.__dict__.pop("_accept", None)))

    def _in(self, r, fmt=None):
        """The learner's answer cell (merged across the answer columns when the layout has more than one)."""
        a0, a1 = self.L["ans"]
        fmt = fmt or self.b.F["in"]
        if a1 > a0:
            self.ws.merge_range(r, a0, r, a1, "", fmt)
        self.ws.write_blank(r, a0, None, fmt)

    def _lit_check(self, r, accepted):
        if not self.b.with_solutions:
            return
        if getattr(self.b, "v4", False):
            # Edition 4: no answer may be visible on the module sheet. The accepted answers live on the Solutions sheet
            # and the Check formula looks them up there (written by write_lit_check once that sheet exists).
            self._accept = [str(a) for a in accepted]
            return
        inp = xl_rowcol_to_cell(r, self.acol)
        conds = ",".join(f'LOWER(TRIM({inp}))="{_q(str(a).lower())}"' for a in accepted)
        self.ws.write_formula(r, self.L["chk"][0], f'=IF({inp}="","",IF(OR({conds}),"✓ Correct","✗ Try again"))',
                              self.b.F["chk"], "")

    def _dv(self, r, source):
        items = [str(x) for x in source]
        if any("," in x or '"' in x for x in items) or len(",".join(items)) > 255:   # Excel would repair (delete) the list
            raise ValueError(f"drop-down items cannot hold a comma or a quote, max 255 characters: {items}")
        self.ws.data_validation(r, self.acol, r, self.acol, {"validate": "list", "source": list(source)})

    # ------------------------------------------------------------------ question types
    def mc(self, text, options, answer, how):
        assert answer in "ABCD"[:len(options)] and len(answer) == 1
        r, full = self._row("mc", text, options)
        self._in(r)
        self._dv(r, "ABCD"[:len(options)])
        self._lit_check(r, [answer])
        self._sol("mc", r, text, f"{answer}.  {options['ABCD'.index(answer)]}", how)

    def yn(self, text, answer, how):
        assert answer in ("Yes", "No")
        r, _ = self._row("yn", text)
        self._in(r)
        self._dv(r, ["Yes", "No"])
        self._lit_check(r, [answer])
        self._sol("yn", r, text, answer, how)

    def tf(self, text, answer: bool, how):
        a = "True" if answer else "False"
        r, _ = self._row("tf", text)
        self._in(r)
        self._dv(r, ["True", "False"])
        # Excel turns a typed True into the logical TRUE; LOWER(TRIM(TRUE)) = "true" so the check still works.
        self._lit_check(r, [a])
        self._sol("tf", r, text, a, how)

    def pick(self, text, choices, answer, how):
        """Choose one word from a short drop-down list, e.g. Data / Information."""
        assert answer in choices
        r, _ = self._row("pick", text)
        self._in(r)
        self._dv(r, choices)
        self._lit_check(r, [answer])
        self._sol("pick", r, text, answer, how)

    def short(self, text, answer, how, alts=(), kind="short"):
        r, _ = self._row(kind, text)
        self._in(r)
        self._lit_check(r, [answer, *alts])
        self._sol(kind, r, text, answer, how)

    def do(self, text, answer, how, alts=()):
        """A hands-on task whose result is a word / short text (e.g. 'which store is now at the top?')."""
        self.short(text, answer, how, alts, kind="do")

    def open(self, text, model, how="Compare your answer with the model answer; your own words are fine."):
        """A written answer (a sentence or two): no automatic check; the Solutions sheet shows a model answer."""
        r, _ = self._row("open", text)
        a0 = self.acol
        self.ws.merge_range(r, a0, r, self.L["last"], "", self.b.F["in"])
        self.ws.set_row(r, max(13.5 * _lines(text, self.L["qchars"]) + 4, 40))
        self._sol("open", r, text, "Model answer: " + model, how)

    def num(self, text, formula, value, how, fmt="int", tol=None, do=False, dynamic=False):
        """Number answer. `formula` is the live Excel formula placed on the Solutions sheet (or None for a typed value)."""
        kind = "do" if do else "num"
        r, _ = self._row(kind, text)
        self._in(r, self.b.nf(fmt, bg_color="#FFFFFF", border=2, border_color=GOLD))
        if tol is None:
            tol = {"pct": 0.0006, "pct0": 0.006, "pct2": 0.00006, "dec1": 0.051, "dec2": 0.0051, "dec3": 0.00051}.get(fmt, 0.5)
        self.kinds[-1] = kind
        self._sol("num", r, text, value, how, formula=formula, value=value, fmt=fmt, tol=tol, dynamic=dynamic)

    def write_lit_check(self, row):
        r, inp = row["row"], xl_rowcol_to_cell(row["row"], self.acol)
        key = f"Solutions!{row['acc_cell']}"
        fx = f'=IF({inp}="","",IF(ISNUMBER(FIND("|"&LOWER(TRIM({inp}))&"|",{key})),"✓ Correct","✗ Try again"))'
        self.ws.write_formula(r, self.L["chk"][0], fx, self.b.F["chk"], "")

    def write_num_check(self, row):
        r, inp = row["row"], xl_rowcol_to_cell(row["row"], self.acol)
        key = f"Solutions!{row['sol_cell']}"
        tol = row["tol"]
        if row["fmt"].startswith("pct"):
            ok = f"OR(ABS({inp}-{key})<={tol},ABS({inp}/100-{key})<={tol})"
        else:
            ok = f"ABS({inp}-{key})<={tol}"
        fx = f'=IF({inp}="","",IF(ISNUMBER({inp}),IF({ok},"✓ Correct","✗ Try again"),"✗ Type a number only"))'
        self.ws.write_formula(r, self.L["chk"][0], fx, self.b.F["chk"], "")

    # ------------------------------------------------------------------ tutor section / student section
    def tutor(self, intro=None):
        """Start the TUTOR SECTION at the top of the sheet. Returns the tutor-block writer (learn/tutor.py)."""
        import tutor as T
        assert self.n == 0, f"{self.name}: the tutor section must come before the questions"
        self.has_tutor = True
        self.banner("TUTOR SECTION  ·  teach the slides with these notes, tables and worked steps",
                    intro or ("Your tutor works through this part with the class after the module's slides. Every mini-section "
                              "has a short note, the data it uses, numbered steps and a worked solution; every result is a live "
                              "formula on the bootcamp data, so you can click it and see how it was worked out."), TEAL)
        self.tutor_obj = T.Tutor(self)
        return self.tutor_obj

    def student(self, intro=None):
        """Start the STUDENT SECTION (call after the tutor section, before the questions)."""
        if self.tutor_obj is not None:
            self.tutor_obj.close()
        self.banner("STUDENT SECTION  ·  your turn, in class",
                    intro or ("Answer the questions, then solve the practice tables at the end by following the tutor's worked "
                              "examples above. Type in the white cells with the gold border; the Check column tells you at once "
                              "whether you are right. The Solutions sheet (last tab) explains every answer."), NAVY)

    def table_row_sol(self, r, text, answer, how, kind="table"):
        """Register a self-checking practice table / checklist item (numbered like a question) for the Solutions sheet."""
        self.kinds.append(kind)
        self.b.sol_rows.append(dict(sheet=self.name, code=self.code, title=self.title, qid=f"Q{self.n}", qtext=text,
                                    answer=answer, how=how, formula=None, value=None, fmt="gen", kind=kind, row=r,
                                    cell=xl_rowcol_to_cell(r, self.acol), check=None, tol=None, sheet_obj=self, dynamic=False))

    # ------------------------------------------------------------------ finish
    @property
    def nq(self):
        return self.n

    def kinds_order(self):
        seen = []
        for k in self.kinds:
            if k not in seen:
                seen.append(k)
        return seen

    def finish(self):
        if self.practice:
            import tutor as T
            T.replay(self)
        self._header()
        self.ws.freeze_panes(2, 0)
        self.ws.set_landscape()
        self.ws.fit_to_pages(1, 0)
        self.ws.repeat_rows(0, 1)
