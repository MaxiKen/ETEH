"""Tutor Practicals kit: one small, simple example per slide topic.

A topic is plain data:
    T("1.8.8", "Basic Math Formulas", "One-line note.",
      data=[["Item", "Price", "Qty"], ["Rice", 45000, 2], ...],      # tiny block (or a list of blocks)
      tasks=[("Total for Rice: Price x Qty", "=C~1*D~1", "naira")],   # yellow cell + grey answer + hidden finished formula
      steps=[("Select B~h:D~n > Ctrl+T", "A striped table")],         # things done with the mouse
      chart=dict(type="column", cats="B~1:B~n", vals=["C~1:C~n"], title="..."))

Row tokens inside formulas / chart ranges: ~h header row, ~1..~9 data rows, ~n last data row of block 1,
~n2 / ~n3 last row of block 2 / 3.  Columns are written as plain letters (block 1 starts at column B).

Layout of every topic (vertical, nothing overlaps):
    band   "1.8.8  Basic Math Formulas"
    note   one or two lines
    data   block(s) side by side
    tasks  label (B:E) | TYPE HERE (F, yellow) | ANSWER (G, grey)
           + a hidden, collapsed row underneath: the finished live formula and its text (click + to open)
    steps  DO (B:E) | YOU SHOULD SEE (F:N)  (+ optional hidden finished result grid)
    chart  below everything

The workbook is rendered twice: pass 1 writes the formulas, pycel calculates them, pass 2 writes the
results as the grey answers and as the cached values of the finished formulas.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import tempfile

import xlsxwriter
from xlsxwriter.utility import xl_cell_to_rowcol, xl_col_to_name, xl_rowcol_to_cell

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

TEAL, NAVY, GOLD = "#0E6E6E", "#1F3A5F", "#C9A227"
YELLOW, GREY, NOTE = "#FFF2A8", "#ECECEC", "#EEF6F6"
ABOUT, LINK = "#F5F5F5", "#FFF6DC"
WHY, MISTAKE, TIP, LGOLD = "#E8F0FA", "#FCE8E6", "#E9F5E1", "#FBF1D3"
PRAC, LPRAC = "#2E6B3A", "#F1F8EE"
LIVE, LLIVE, INPUT = "#5B3A8E", "#F3EEFA", "#DDEBF7"
CF_STYLES = {"bad": dict(bg_color="#F8CBAD", font_color="#9C0006", bold=True), "good": dict(bg_color="#C6EFCE", font_color="#006100", bold=True),
             "pick": dict(bg_color="#FFEB9C", font_color="#7F6000", bold=True), "blue": dict(bg_color="#BDD7EE", font_color="#1F3A5F", bold=True)}
FMTS = {"int": "#,##0", "dec1": "#,##0.0", "dec2": "#,##0.00", "dec3": "0.000", "dec4": "0.0000", "pct": "0.0%",
        "pct0": "0%", "naira": "₦#,##0", "naira2": "₦#,##0.00", "date": "yyyy-mm-dd", "time": "hh:mm", "gen": "General",
        "text": "@", "dt": "yyyy-mm-dd hh:mm", "mon": "mmm yyyy", "pct1": "0.0%"}


def valid_num_format(code):
    """True when Excel can read the number format code (letters only as date/time/E codes, quoted or escaped)."""
    if code in ("General", "@"):
        return True
    s = re.sub(r'"[^"]*"', "", code)                 # quoted text
    s = re.sub(r"\\.", "", s)                       # escaped characters
    s = re.sub(r"\[[^\]]*\]", "", s)                # [Red], [<100], [$-409], [h]
    s = re.sub(r"_.|\*.", "", s)                      # spacing and fill characters
    s = re.sub(r"General", "", s, flags=re.I)
    s = re.sub(r"AM/PM|A/P|E[+-]|e[+-]", "", s)
    if s.count('"') or s.count("[") != s.count("]"):
        return False
    return not re.search(r"[^0#?.,%;:/\-+()$ dmyhsDMYHSbBgGe@₦€£¥×]", s) and not re.search(r"[A-Za-z]", re.sub(r"[dmyhsDMYHSbBgGe]", "", s))
LAST = 13                     # column N
CHART_TYPES = {"column", "bar", "line", "pie", "doughnut", "scatter", "area", "radar"}


def T(code, title, note="", **kw):
    return dict(code=code, title=title, note=note, **kw)


def apply_text(modules, text, prefix="T"):
    """Merge a week's explanation text (concept / about / link / why / mistake / tip / pic / more, keyed by topic
    code) into its topics. text: a dict, or a module whose dicts named <prefix><digits> are merged.
    'more' = extra data blocks appended after the topic's own blocks. A module-level dict KEY maps a module number
    (e.g. "1.1") to its KEY POINTS list."""
    keys = {}
    if not isinstance(text, dict):
        keys = getattr(text, "KEY", {})
        parts = [v for k, v in vars(text).items() if re.fullmatch(prefix + r"\d+", k) and isinstance(v, dict)]
        text = {}
        for part in parts:
            dup = set(part) & set(text)
            assert not dup, f"topic text given twice: {sorted(dup)}"
            text.update(part)
    codes = {t["code"] for m in modules for t in m["topics"]}
    unknown = sorted(set(text) - codes)
    assert not unknown, f"text for unknown topics: {unknown}"
    for m in modules:
        num = m["sheet"].split()[0]
        if num in keys:
            m["key"] = keys[num]
        for t in m["topics"]:
            extra = dict(text.get(t["code"], {}))
            more = extra.pop("more", None)
            t.update(extra)
            if more:
                d = t.get("data") or []
                if d and not isinstance(d[0], dict):
                    d = [dict(rows=d)]
                t["data"] = list(d) + list(more)
    bad = sorted(set(keys) - {m["sheet"].split()[0] for m in modules})
    assert not bad, f"key points for unknown modules: {bad}"
    return modules


def M(sheet, title, topics, intro=""):
    return dict(sheet=sheet, title=title, topics=topics, intro=intro)


def _is_date(v):
    return isinstance(v, (dt.date, dt.datetime))


class _Render:
    def __init__(self, path, week, title, modules, values=None, scratch=False):
        self._dvx = {}                                    # hidden helper columns used per sheet for comma lists
        self.path, self.week, self.title, self.modules = path, week, title, modules
        self.values = values or {}
        self.scratch = scratch
        self.targets = []                                   # (key, sheet, cell, formula, spill_rows)
        self.wb = xlsxwriter.Workbook(path, {"use_future_functions": not scratch, "strings_to_numbers": False,
                                             "strings_to_formulas": False})
        self.wb.set_calc_mode("auto")
        self._f = {}
        self.tables = set()

    # ------------------------------------------------------------------ formats
    def f(self, **k):
        key = json.dumps(k, sort_keys=True)
        if key not in self._f:
            if "num_format" in k and not valid_num_format(k["num_format"]):
                raise ValueError(f"invalid Excel number format {k['num_format']!r} (Excel would repair the file)")
            base = {"font_name": "Calibri", "font_size": 11, "valign": "top"}
            base.update(k)
            self._f[key] = self.wb.add_format(base)
        return self._f[key]

    def nf(self, kind, **k):
        return self.f(num_format=FMTS.get(kind or "gen", kind or "General"), **k)

    # ------------------------------------------------------------------ helpers
    @staticmethod
    def rows_for(text, width_chars):
        lines = 0
        for part in str(text).split("\n"):
            lines += max(1, -(-len(part) // max(width_chars, 10)))
        return lines

    def resolve(self, s, h, ns):
        """~h header row of block 1, ~k data row k of block 1, ~nK last data row of block K.
        {Field} column letter of Field in block 1, {K:Field} in block K, {Field:} its whole data range,
        {Field@k} the cell in data row k. {K:h} / {K:1} / {K:n} header, first and last row numbers of block K."""
        pos = getattr(self, "_pos", None) or [dict(h=h, c0=1, n=ns[0] if ns else 0, hdr=[])]

        def fld(m):
            k = int(m.group(1) or 1)
            name, tail = m.group(2), m.group(3) or ""
            p = pos[k - 1]
            if name in ("h", "n") or name.isdigit():
                return str(p["h"] + 1 + (0 if name == "h" else p["n"] if name == "n" else int(name)))
            if name not in p["hdr"]:
                if re.search(r"[,;]", name) or not p["hdr"]:      # array constant such as {1,2,3}: leave it alone
                    return m.group(0)
                raise KeyError(f"field {name!r} not in block {k}: {p['hdr']}")
            col = xl_col_to_name(p["c0"] + p["hdr"].index(name))
            if tail == ":":
                return f"{col}{p['h'] + 2}:{col}{p['h'] + 1 + p['n']}"
            if tail.startswith("@"):
                return f"{col}{p['h'] + 1 + int(tail[1:])}"
            return col
        s = re.sub(r"\{(?:(\d+):)?([A-Za-z_0-9][^{}:@\"]*?)(:|@\d+)?\}", fld, s)

        def rep(m):
            t = m.group(1)
            if t == "h":
                return str(pos[0]["h"] + 1)
            if t.startswith("n"):
                k = int(t[1:] or 1)
                return str(pos[k - 1]["h"] + 1 + pos[k - 1]["n"])
            return str(pos[0]["h"] + 1 + int(t))
        return re.sub(r"~(h|n\d?|\d+)", rep, s)

    def write_value(self, ws, r, c, v, fmt_kind, **style):
        if type(v).__module__ == "numpy":                 # numpy scalars would otherwise be written as text
            v = v.item()
        if v is None:
            ws.write_blank(r, c, None, self.nf(fmt_kind, **style))
        elif isinstance(v, bool):
            ws.write_boolean(r, c, v, self.nf(fmt_kind, **style))
        elif _is_date(v):
            kind = fmt_kind if fmt_kind and fmt_kind not in ("gen", "int") else ("dt" if isinstance(v, dt.datetime) and (v.hour or v.minute) else "date")
            if isinstance(v, dt.datetime):
                ws.write_datetime(r, c, v, self.nf(kind, **style))
            else:
                ws.write_datetime(r, c, dt.datetime(v.year, v.month, v.day), self.nf(kind, **style))
        elif isinstance(v, (int, float)):
            ws.write_number(r, c, v, self.nf(fmt_kind, **style))
        else:
            ws.write_string(r, c, str(v), self.nf(fmt_kind if fmt_kind == "text" else "gen", **style))

    # ------------------------------------------------------------------ build
    def build(self):
        wb = self.wb
        wb.set_properties({"title": f"ETEH Week {self.week} Tutor Practicals", "subject": self.title, "author": "ETEH Bootcamp",
                           "company": "ETEH", "keywords": "tutor, practicals, interactive", "comments": "Tutor-only class demo workbook",
                           "created": dt.datetime(2026, 11, 2, 8, 0)})
        start = wb.add_worksheet("Start_Here")
        sheets = []
        for m in self.modules:
            ws = wb.add_worksheet(m["sheet"])
            sheets.append((m, ws))
        self.live_index = []
        for m, ws in sheets:
            self.module_sheet(m, ws)
        self.start_sheet(start)
        wb.close()

    def start_sheet(self, ws):
        ws.hide_gridlines(0)                                 # gridlines on: students see the cell grid
        ws.set_column("A:A", 2)
        ws.set_column("B:B", 16)
        ws.set_column("C:C", 62)
        ws.set_column("D:D", 12)
        ws.write("B2", f"{self.title}", self.f(bold=True, font_size=20, font_color=NAVY))
        ws.write("B3", "Tutor practicals: one small example per slide topic", self.f(italic=True, font_size=12, font_color=TEAL))
        data = f"Week{self.week}_Data"
        how = [
            ("What it is", "The class demo workbook: one example per slide topic, in slide order. Each topic starts with the "
                              "CONCEPT, shows the example and ends with the CONCLUSION."),
            ("How a topic reads", "CONCEPT first. Then only what that topic needs: a PRACTICAL with a real file, THE DATA (a table "
                                  "on the sheet), Do this (formulas to type live), DO / YOU SHOULD SEE (mouse steps), a CONCLUSION "
                                  "or IN PRACTICE line, and sometimes a WHY IT MATTERS, COMMON MISTAKE or TIP. Talk-only topics "
                                  "are short on purpose."),
            ("PRACTICAL (green)", f"A real file from the {data} folder next to this workbook. The routine: insert a new sheet, "
                                  "import the file onto it and look at it, delete that sheet, then go back to the week sheet. "
                                  "Copy the whole 00_Tutor_Practicals folder to the laptop so the files sit beside the workbook."),
            ("Yellow cell", "TYPE HERE: type the formula here."),
            ("Grey cell", "ANSWER: what the yellow cell should show. If you get the same, it worked."),
            ("+ button (left edge)", "Opens the hidden row under a formula: the finished version, already working. Use it if "
                                     "time is short."),
            ("DO / YOU SHOULD SEE", "Mouse steps (sort, filter, Power Query, PivotTables, charts) and what appears."),
            ("Pictures", "Diagrams that explain an idea at a glance: flows, before/after, click paths, joins, formula "
                         "anatomy and small charts drawn from the topic's own data."),
            ("KEY POINTS", "At the end of every sheet: a short recap of the module."),
            ("INTERACTIVE (purple)", "A live block: change a blue cell (or type into it) and the green cells react at once. The "
                                     "numbered steps say what to do and what appears; the last step resets the block. The full "
                                     "list is under INTERACTIVE MENU below."),
            ("Excel version", "Built for Excel 2021 for Windows (Power Query From PDF and From Folder need the Windows desktop app)."),
        ]
        r = 5
        for k, v in how:
            ws.write(r, 1, k, self.f(bold=True, font_color=NAVY, text_wrap=True))
            ws.write(r, 2, v, self.f(text_wrap=True))
            ws.set_row(r, 15 * self.rows_for(v, 60))
            r += 1
        ws.write(r, 1, "TYPE HERE", self.f(bold=True, bg_color=YELLOW, border=1, align="center"))
        ws.write(r, 2, "← the yellow cell looks like this", self.f(italic=True, font_color="#666666"))
        r += 1
        ws.write(r, 1, "Answer", self.f(italic=True, bg_color=GREY, font_color="#444444", border=1, align="center"))
        ws.write(r, 2, "← the grey answer cell looks like this", self.f(italic=True, font_color="#666666"))
        r += 2
        ws.write(r, 1, "Sheet", self.f(bold=True, font_color="white", bg_color=TEAL, border=1))
        ws.write(r, 2, "Module", self.f(bold=True, font_color="white", bg_color=TEAL, border=1))
        ws.write(r, 3, "Topics", self.f(bold=True, font_color="white", bg_color=TEAL, border=1, align="center"))
        r += 1
        tot = 0
        for m in self.modules:
            ws.write_url(r, 1, f"internal:'{m['sheet']}'!A1", self.f(font_color="#0563C1", underline=1, border=1), m["sheet"])
            ws.write(r, 2, m["title"], self.f(border=1))
            ws.write_number(r, 3, len(m["topics"]), self.f(border=1, align="center"))
            tot += len(m["topics"])
            r += 1
        ws.write(r, 2, "Total topics", self.f(bold=True, border=1))
        ws.write_number(r, 3, tot, self.f(bold=True, border=1, align="center"))
        pracs = [(t["code"], t["practical"]) for m in self.modules for t in m["topics"] if t.get("practical")]
        if pracs:
            files = {}
            for code, p in pracs:
                for f in (p["file"] if isinstance(p["file"], (list, tuple)) else [p["file"]]):
                    files.setdefault(f, []).append(code) if code not in files.get(f, []) else None
            r += 2
            ws.write(r, 1, "Topic(s)", self.f(bold=True, font_color="white", bg_color=PRAC, border=1))
            ws.merge_range(r, 2, r, 3, f"File in {data}", self.f(bold=True, font_color="white", bg_color=PRAC, border=1))
            r += 1
            for f, codes in files.items():
                ws.write(r, 1, ", ".join(codes), self.f(border=1, text_wrap=True))
                ws.merge_range(r, 2, r, 3, f, self.f(border=1))
                r += 1
        r = self.live_menu(ws, r + 2)
        ws.activate()

    def live_menu(self, ws, r):
        """Start_Here: colour key for INTERACTIVE blocks and a clickable list of every block."""
        idx = getattr(self, "live_index", None)
        if not idx:
            return r
        ws.merge_range(r, 1, r, 3, f"INTERACTIVE MENU  ·  {len(idx)} live blocks", self.f(bold=True, font_color="white", bg_color=LIVE))
        r += 1
        key = [("input", "Blue: you change or type in it", 250000), ("hl", "Red: the miswritten cell to correct", 25),
               ("typed", "Orange: a typed value (no formula)", 250), ("out", "Green: a live formula that reacts", 275)]
        for role, text, sample in key:
            ws.write(r, 1, sample, self.f(**self.LIVE_STYLE[role], align="center"))
            ws.write(r, 2, text, self.f(italic=True, font_color="#444444"))
            r += 1
        r += 1
        for c, h in ((1, "Topic"), (2, "What it shows"), (3, "Go")):
            ws.write(r, c, h, self.f(bold=True, font_color="white", bg_color=LIVE, border=1))
        r += 1
        for code, title, sheet, row in idx:
            ws.write(r, 1, code, self.f(border=1))
            ws.write(r, 2, title, self.f(border=1, text_wrap=True))
            ws.write_url(r, 3, f"internal:'{sheet}'!B{row + 1}", self.f(font_color="#0563C1", underline=1, border=1), "open ►")
            r += 1
        return r

    def module_sheet(self, m, ws):
        ws.hide_gridlines(0)                                 # gridlines on: students see the cell grid
        ws.outline_settings(True, False, True, False)        # outline symbols ABOVE the hidden detail rows
        ws.set_column("A:A", 2)
        ws.set_column("B:E", 13)
        ws.set_column("F:F", 22)
        ws.set_column("G:G", 24)
        ws.set_column("H:Z", 12)
        ws.write_url("B1", "internal:'Start_Here'!A1", self.f(font_color="#0563C1", underline=1), "◄ Start_Here")
        ws.write("B2", m["title"], self.f(bold=True, font_size=18, font_color=NAVY))
        r = 3
        if m.get("intro"):
            ws.merge_range(r, 1, r, LAST, m["intro"], self.f(italic=True, text_wrap=True, font_color="#444444"))
            ws.set_row(r, 15 * self.rows_for(m["intro"], 150))
            r += 1
        r += 1
        self._w = {}
        for t in m["topics"]:
            r = self.topic(ws, m, t, r) + 1
        if m.get("key"):
            ws.merge_range(r, 1, r, LAST, f"KEY POINTS · {m['title'].replace('Module ', '')}",
                           self.f(bold=True, font_size=12, font_color="white", bg_color=NAVY, valign="vcenter"))
            ws.set_row(r, 20)
            r += 1
            for i, k in enumerate(m["key"], 1):
                ws.write(r, 1, f"{i}", self.f(bold=True, font_color=NAVY, bg_color=LGOLD, align="right"))
                ws.merge_range(r, 2, r, LAST, k, self.f(text_wrap=True, bg_color=LGOLD))
                ws.set_row(r, 15 * self.rows_for(k, 138) + 3)
                r += 1
        base = {1: 13, 2: 13, 3: 13, 4: 13, 5: 22, 6: 24}
        for c, w in sorted(self._w.items()):
            if w > base.get(c, 12):
                ws.set_column(c, c, min(w, 28))
        ws.set_landscape()
        ws.fit_to_pages(1, 0)

    # ------------------------------------------------------------------ one topic
    def topic(self, ws, m, t, r):
        sh = m["sheet"]
        ws.merge_range(r, 1, r, LAST, f"{t['code']}   {t['title']}",
                       self.f(bold=True, font_size=12, font_color="white", bg_color=TEAL, valign="vcenter"))
        ws.set_row(r, 20)
        r += 1
        con = t.get("concept")
        if con:
            if isinstance(con[0], str):
                con = [con]
            for i, (term, expl) in enumerate(con):
                r = self.labelled(ws, r, "CONCEPT" if i == 0 else "", term, expl, NOTE)
        elif t.get("note"):
            ws.merge_range(r, 1, r, LAST, t["note"], self.f(text_wrap=True, bg_color=NOTE, font_color="#1A1A1A"))
            ws.set_row(r, 15 * self.rows_for(t["note"], 150) + 2)
            r += 1
        r = self.pictures(ws, r, t.get("pic"))
        r = self.practical(ws, m, t, r)
        if t.get("about"):
            r = self.labelled(ws, r, "THE DATA", None, self.fill(t["about"], t), ABOUT)
        # ---- data blocks: side by side by default; a block with below=True starts a new band underneath
        blocks = t.get("data")
        if blocks and not isinstance(blocks[0], dict):
            blocks = [dict(rows=blocks)]
        blocks = blocks or []
        self._pos = []
        h = r
        if blocks:
            bands = []
            for b in blocks:
                if b.get("below") or not bands:
                    bands.append([])
                bands[-1].append(b)
            r0 = r
            for band in bands:
                nxt = 1                                   # next free column (B)
                cap = any(b.get("caption") for b in band if not b.get("under"))
                hrow0 = r0 + (1 if cap else 0)
                bottom, prev = hrow0, None
                for b in band:
                    if b.get("under") and prev is not None:   # stacked under the previous block, same columns
                        c0 = prev["_c0"]
                        hrow = prev["_end"] + 2 + (1 if b.get("caption") else 0)
                    else:
                        c0 = xl_cell_to_rowcol(b["at"] + "1")[1] if b.get("at") else nxt
                        hrow = hrow0
                    b["_c0"] = c0
                    if b.get("caption"):
                        ws.write(hrow - 1, c0, b["caption"], self.f(bold=True, italic=True, font_color=NAVY))
                    self.block(ws, b, hrow)
                    b["_end"] = hrow + len(b["rows"]) - 1
                    width = max(len(x) for x in b["rows"])
                    nxt = max(nxt, c0 + width + 1)
                    bottom = max(bottom, b["_end"])
                    prev = b
                    self._pos.append(dict(h=hrow, c0=c0, n=len(b["rows"]) - 1, hdr=[str(x) for x in b["rows"][0]]))
                r0 = bottom + 2
            h = self._pos[0]["h"]
            r = r0
        ns = [p["n"] for p in self._pos] or [0]
        # ---- tasks
        tasks = t.get("tasks") or []
        if tasks:
            ws.merge_range(r, 1, r, 4, "Do this", self.f(bold=True, font_color=NAVY, bottom=1))
            ws.write(r, 5, "TYPE HERE", self.f(bold=True, font_color=NAVY, bottom=1, align="center"))
            ws.write(r, 6, "Answer", self.f(bold=True, font_color=NAVY, bottom=1, align="center"))
            r += 1
        for i, tk in enumerate(tasks):
            if isinstance(tk, (tuple, list)):
                tk = dict(zip(("label", "formula", "fmt"), tk))
            r = self.task(ws, sh, t, i, tk, r, h, ns)
        # ---- steps
        steps = t.get("steps") or []
        if steps:
            ws.merge_range(r, 1, r, 4, "Do", self.f(bold=True, font_color=NAVY, bottom=1))
            ws.merge_range(r, 5, r, LAST, "You should see", self.f(bold=True, font_color=NAVY, bottom=1))
            r += 1
        for st in steps:
            do, see = self.resolve(st[0], h, ns), self.resolve(st[1], h, ns)
            n = max(self.rows_for(do, 50), self.rows_for(see, 115))
            ws.merge_range(r, 1, r, 4, "▶ " + do, self.f(text_wrap=True))
            ws.merge_range(r, 5, r, LAST, see, self.f(text_wrap=True, italic=True, bg_color=GREY, font_color="#333333"))
            ws.set_row(r, 15 * n + 2)
            r += 1
        if t.get("result"):
            r = self.result_grid(ws, t, r)
        # ---- chart
        if t.get("chart"):
            r = self.chart(ws, sh, t["chart"], r, h, ns)
        for k, lv in enumerate(t.get("live") or []):
            r = self.live(ws, sh, t, lv, r, h, ns, k)
        if t.get("link"):
            lab = t.get("link_label") or ("CONCLUSION" if (t.get("data") or t.get("tasks")) else "IN PRACTICE")
            r = self.labelled(ws, r, lab, None, self.fill(t["link"], t), LINK)
        r = self.pictures(ws, r, t.get("pic_end"))
        for key, lab, bg in (("why", "WHY IT MATTERS", WHY), ("mistake", "COMMON MISTAKE", MISTAKE), ("tip", "TIP", TIP)):
            if t.get(key):
                r = self.labelled(ws, r, lab, None, self.fill(t[key], t), bg)
        return r

    def practical(self, ws, m, t, r):
        """PRACTICAL block: a real file from the week's data folder, imported live on a scratch sheet.
        practical=dict(file="orders.csv" or [..], steps=[(do, see), ...], sheet=True, query=True, close=None)
        sheet=True wraps the steps in 'insert a new sheet' ... 'delete it'; query=True also deletes the query."""
        p = t.get("practical")
        if not p:
            return r
        files = p["file"] if isinstance(p["file"], (list, tuple)) else [p["file"]]
        folder = f"Week{self.week}_Data"
        names = [f if f.startswith("Week") else f"{folder}\\{f}" for f in files]
        head = f"PRACTICAL   ·   {'Files' if len(names) > 1 else 'File'}: " + "   ·   ".join(names)
        ws.merge_range(r, 1, r, LAST, head, self.f(bold=True, font_color="white", bg_color=PRAC, valign="vcenter"))
        ws.set_row(r, 18)
        r += 1
        steps = list(p["steps"])
        if p.get("sheet", True):
            steps.insert(0, (f"Right-click the '{m['sheet']}' tab > Insert > Worksheet > OK (or Shift+F11)",
                             "A blank sheet appears among the week's sheets. Import onto it, never onto the week sheet"))
            close = p.get("close") or ("Delete the sheet: right-click its tab > Delete"
                                       + (". Then Data > Queries & Connections > right-click the query > Delete" if p.get("query", True) else ""))
            back = ("The rows below on this sheet explain the idea" if (t.get("data") or t.get("result") or t.get("tasks"))
                    else "Back on this sheet, finish with the line below")
            steps.append((close, "The workbook is back as it was. " + back))
        for i, (do, see) in enumerate(steps, 1):
            n = max(self.rows_for(do, 46), self.rows_for(see, 115))
            ws.merge_range(r, 1, r, 4, f"{i}.  {do}", self.f(text_wrap=True, bg_color=LPRAC, valign="top"))
            ws.merge_range(r, 5, r, LAST, see, self.f(text_wrap=True, italic=True, bg_color=GREY, font_color="#333333", valign="top"))
            ws.set_row(r, 15 * n + 2)
            r += 1
        return r + 1

    # ------------------------------------------------------------------ interactive block
    LIVE_STYLE = {
        "head": dict(bold=True, font_color="white", bg_color=NAVY, border=1, text_wrap=True),
        "label": dict(bold=True, font_color=NAVY),
        "input": dict(bold=True, font_color="#1F4E9E", bg_color=INPUT, border=2, border_color="#2F75B5"),
        "out": dict(bold=True, bg_color="#E2F0D9", border=1, border_color="#70AD47"),
        "typed": dict(bold=True, bg_color="#FCE4D6", border=1, border_color="#C55A11"),
        "hl": dict(bold=True, bg_color="#FF9999", border=2, border_color="#C00000"),
        "note": dict(italic=True, font_color="#666666"),
        "cell": dict(border=1, border_color="#BBBBBB"),
        "bar": dict(font_name="Consolas", font_color=TEAL, bold=True),
    }

    def _lv_tok(self, s, r0, h, ns):
        """@C3 = column C, row 3 of the interactive grid. Then the usual data-block tokens ({Field:}, ~1 ...)."""
        s = re.sub(r"@(\$?)([A-Z]{1,2})(\$?)(\d+)", lambda m: f"{m.group(1)}{m.group(2)}{m.group(3)}{r0 + int(m.group(4))}", s)
        return self.resolve(s, h, ns) if self._pos or "~" in s else s

    def live(self, ws, sh, t, lv, r, h, ns, k=0):
        """INTERACTIVE block: a small live grid (input cells, typed cells, live formulas, dropdowns, conditional
        formatting) and numbered steps: what to look at, what to change, and what appears."""
        if getattr(self, "live_index", None) is not None:
            self.live_index.append((t["code"], lv["title"], sh, r))
        ws.merge_range(r, 1, r, LAST, f"INTERACTIVE   ·   {lv['title']}",
                       self.f(bold=True, font_color="white", bg_color=LIVE, valign="vcenter"))
        ws.set_row(r, 18)
        r += 1
        if lv.get("intro"):
            ws.merge_range(r, 1, r, LAST, lv["intro"], self.f(italic=True, text_wrap=True, bg_color=LLIVE, font_color="#333333"))
            ws.set_row(r, 15 * self.rows_for(lv["intro"], 150) + 2)
            r += 1
        grid = lv.get("grid") or []
        r0 = r                               # Excel row number of grid row 1 is r0 + 1 (0-based r0)
        hide = set(lv.get("hide") or [])
        for gi, row in enumerate(grid, 1):
            for cj, cell in enumerate(row):
                c = 1 + cj
                if cell is None:
                    continue
                if not isinstance(cell, dict):
                    cell = dict(v=cell)
                v, role, kind = cell.get("v"), cell.get("role", "cell"), cell.get("fmt", "gen")
                if kind == "bar":                     # the bar style, not a number format
                    role, kind = "bar", "gen"
                st = dict(self.LIVE_STYLE[role])
                if cell.get("wrap"):
                    st["text_wrap"] = True
                if cell.get("span", 0) <= 1:
                    cell.pop("span", None)
                if cell.get("span"):
                    st.setdefault("text_wrap", True)
                as_text = bool(cell.get("tok") or cell.get("text"))   # show a formula as text, e.g. "=@C4*@E2"
                if cell.get("tok") and isinstance(v, str):
                    v = self._lv_tok(v, r0, h, ns)
                if isinstance(v, str) and v.startswith("=") and not as_text:
                    f = self._lv_tok(v, r0, h, ns)
                    key = f"{t['code']}~L{k}:{gi}:{cj}"
                    val = cell.get("ans", self.values.get(key))
                    if cell.get("span"):
                        ws.merge_range(r, c, r, c + cell["span"] - 1, None, self.nf(kind, **st))
                    if cell.get("dyn"):                     # one-cell dynamic-array formula (array maths inside, scalar out)
                        ws.write_dynamic_array_formula(r, c, r, c, f, self.nf(kind, **st), _cached(val))
                    elif self.scratch:
                        ws.write_formula(r, c, f, self.nf(kind, **st))
                        if "ans" not in cell:
                            self.targets.append((key, sh, xl_rowcol_to_cell(r, c), f, 0))
                    else:
                        ws.write_formula(r, c, f, self.nf(kind, **st), _cached(val))
                    self._need(c, val if val is not None else 0, kind)
                elif cell.get("span"):
                    if as_text:
                        ws.merge_range(r, c, r, c + cell["span"] - 1, "", self.nf(kind, **st))
                        ws.write_string(r, c, str(v), self.nf(kind, **st))
                    else:
                        ws.merge_range(r, c, r, c + cell["span"] - 1, v, self.nf(kind, **st))
                elif cell.get("across"):                       # Center Across Selection: no merged cells
                    st.update(align="center_across")
                    self.write_value(ws, r, c, v, kind, **st)
                    for x in range(1, cell["across"]):
                        ws.write_blank(r, c + x, None, self.nf(kind, **st))
                else:
                    self.write_value(ws, r, c, v, kind, **st)
                    if not (isinstance(v, str) and role in ("note", "label", "head")):
                        self._need(c, v[:16] if isinstance(v, str) else v, kind)
            opts = {"level": 1, "hidden": True} if gi in hide else ({"collapsed": True} if gi + 1 in hide and gi not in hide else {})
            height = lv.get("heights", {}).get(gi)
            ws.set_row(r, height, None, opts)
            r += 1
        for rng, opt in lv.get("dv") or []:
            rr = self._lv_tok(rng, r0, h, ns)
            o = dict(opt) if isinstance(opt, dict) else {"validate": "list", "source": list(opt)}
            items = [str(x) for x in o["source"]] if isinstance(o.get("source"), list) else None
            if items and (any("," in x or '"' in x for x in items) or len(",".join(items)) > 255):
                # Excel splits an inline list at every comma: put such lists in hidden helper cells and point to them
                k = self._dvx.setdefault(ws.name, 0)
                self._dvx[ws.name] = k + 1
                hc = 60 + k                                   # column BI onwards, hidden
                ws.set_column(hc, hc, None, None, {"hidden": True})
                for j, x in enumerate(items):
                    ws.write_string(r0 + j, hc, x)
                o["source"] = "=" + xl_rowcol_to_cell(r0, hc, True, True) + ":" + xl_rowcol_to_cell(r0 + len(items) - 1, hc, True, True)
            for key in ("source", "value", "minimum", "maximum"):
                if isinstance(o.get(key), str) and o[key].startswith("="):
                    o[key] = self._lv_tok(o[key], r0, h, ns)
            ws.data_validation(rr, o)
        for rng, formula, style in lv.get("cf") or []:
            ws.conditional_format(self._lv_tok(rng, r0, h, ns),
                                  {"type": "formula", "criteria": self._lv_tok(formula, r0, h, ns),
                                   "format": self.wb.add_format(CF_STYLES[style])})
        if grid:
            r += 1
        if lv.get("chart"):                   # a live chart drawn from the grid: it redraws when the inputs change
            c = dict(lv["chart"])
            for key in ("cats", "title_ref"):
                if c.get(key):
                    c[key] = self._lv_tok(c[key], r0, h, ns)
            c["vals"] = [self._lv_tok(v, r0, h, ns) for v in c["vals"]]
            if c.get("combo"):                    # the line series of a combo chart uses the same @ cell tokens
                c["combo"] = dict(c["combo"], vals=self._lv_tok(c["combo"]["vals"], r0, h, ns))
            if c.get("names"):
                c["names"] = [self._lv_tok(n, r0, h, ns) if isinstance(n, str) and n.startswith("@") else n for n in c["names"]]
            r = self.chart(ws, sh, c, r, h, ns)
        steps = list(lv.get("steps") or [])
        if lv.get("reset", True):
            steps.append((lv["reset"] if isinstance(lv.get("reset"), str) else
                          "Reset: press Ctrl+Z until the starting values are back (or retype them)",
                          "Back to the starting values"))
        for i, (do, see) in enumerate(steps, 1):
            do, see = self._lv_tok(do, r0, h, ns), self._lv_tok(see, r0, h, ns)
            n = max(self.rows_for(do, 46), self.rows_for(see, 115))
            ws.merge_range(r, 1, r, 4, f"{i}.  {do}", self.f(text_wrap=True, bg_color=LLIVE, valign="top"))
            sf = self.f(text_wrap=True, italic=True, bg_color=GREY, font_color="#333333", valign="top")
            ws.merge_range(r, 5, r, LAST, "", sf)
            ws.write_string(r, 5, see, sf)                 # always text, even when it starts with "="
            ws.set_row(r, 15 * n + 2)
            r += 1
        return r + 1

    def pictures(self, ws, r, specs):
        """Insert teaching diagrams (pics.py specs) one under another; each reserves enough default-height rows."""
        if not specs:
            return r
        import pics
        if isinstance(specs, tuple):
            specs = [specs]
        for sp in specs:
            path, w, h = pics.render(sp)
            if not self.scratch:
                ws.insert_image(r, 1, path, {"x_offset": 6, "y_offset": 5, "object_position": 1,
                                             "description": f"Diagram: {dict(sp[2]).get('title') or (sp[1][1] if len(sp[1]) > 1 and isinstance(sp[1][1], str) else sp[0])}"})
            r += -(-(h + 12) // 20)
        return r

    def labelled(self, ws, r, label, term, text, bg):
        """One explanation row: bold label in B, text (optionally a bold term first) merged across C:N."""
        ws.write(r, 1, label, self.f(bold=True, font_color=NAVY, bg_color=bg, valign="top", font_size=9))
        cell = self.f(text_wrap=True, bg_color=bg, font_color="#1A1A1A", valign="top")
        full = (f"{term}: " if term else "") + text
        ws.merge_range(r, 2, r, LAST, full, cell)
        if term:
            ws.write_rich_string(r, 2, self.f(bold=True, font_color=NAVY), f"{term}: ", text, cell)
        ws.set_row(r, 15 * self.rows_for(full, 138) + 3)
        return r + 1

    def fill(self, text, t):
        """{a0}, {a1} ... in an explanation = the calculated answer of task 0, 1 ... (so the text always matches)."""
        tasks = t.get("tasks") or []

        def rep(m):
            i = int(m.group(1))
            tk = tasks[i]
            if isinstance(tk, (tuple, list)):
                tk = dict(zip(("label", "formula", "fmt"), tk))
            v = tk["ans"] if "ans" in tk else self.values.get(f"{t['code']}#{i}")
            if v is None:
                return "…"
            return _fmt_text(v, m.group(2) or tk.get("fmt") or "gen")
        return re.sub(r"\{a(\d+)(?::(\w+))?\}", rep, text)

    def _need(self, c, v, kind):
        """Track the display width a data column needs so module_sheet can widen it (avoids ##### on dates/money)."""
        if v is None:
            return
        if _is_date(v):
            w = 16 if (kind == "dt" or (isinstance(v, dt.datetime) and (v.hour or v.minute))) else 10
        elif isinstance(v, bool):
            w = 5
        elif isinstance(v, (int, float)):
            w = len(_fmt_plain(v, kind or "gen")) + 1
        else:
            w = min(len(str(v)), 26)
        self._w[c] = max(self._w.get(c, 0), w + 1)

    def block(self, ws, b, h):
        rows = b["rows"]
        c0 = b["_c0"]
        hdr = [str(x) for x in rows[0]]
        fm = b.get("fmts", {})
        if not b.get("code") and not b.get("plain_header"):
            for j, hname in enumerate(hdr):
                self._need(c0 + j, hname[:16], "gen")
            for row in rows[1:]:
                for j, v in enumerate(row):
                    self._need(c0 + j, v, fm.get(hdr[j], "gen") if j < len(hdr) else "gen")
        hfmt = self.f(bold=True, font_color="white", bg_color=NAVY, border=1, text_wrap=True)
        if b.get("plain_header"):
            hfmt = self.f(border=1, border_color="#BBBBBB")
        if b.get("table"):
            name = b["table"]
            assert name not in self.tables, name
            self.tables.add(name)
            cols = []
            for j, hname in enumerate(hdr):
                cols.append({"header": hname, "format": self.nf(fm.get(hname, "gen"))})
            data = [[None if v is None else v for v in row] for row in rows[1:]]
            ws.add_table(h, c0, h + len(rows) - 1, c0 + len(hdr) - 1,
                         {"name": name, "columns": cols, "style": "Table Style Medium 2"})
            for j, hname in enumerate(hdr):
                ws.write_string(h, c0 + j, hname)
            for i, row in enumerate(data, 1):
                for j, v in enumerate(row):
                    self.write_value(ws, h + i, c0 + j, v, fm.get(hdr[j], "gen"))
            return
        for j, hname in enumerate(hdr):
            if b.get("no_header"):
                break
            ws.write_string(h, c0 + j, hname, hfmt)
        for i, row in enumerate(rows[1:], 1):
            for j, v in enumerate(row):
                kind = fm.get(hdr[j], "gen") if j < len(hdr) else "gen"
                st = dict(border=1, border_color="#BBBBBB")
                if b.get("code"):
                    st = dict(font_name="Consolas", font_size=10, bg_color="#F4F4F4", font_color="#1A1A1A")
                if b.get("hl") and (i, j) in b["hl"]:
                    st["bg_color"] = "#FCE4E4"
                self.write_value(ws, h + i, c0 + j, v, kind, **st)

    def task(self, ws, sh, t, i, tk, r, h, ns):
        key = f"{t['code']}#{i}"
        label = self.resolve(tk["label"], h, ns)
        formula = self.resolve(tk["formula"], h, ns) if tk.get("formula") else None
        kind = tk.get("fmt") or "gen"
        spill = tk.get("spill", 0)
        if formula and re.match(r"=(FILTER|UNIQUE|SORT|SORTBY|SEQUENCE)\(", formula) and not spill:
            raise ValueError(f"{t['code']}: spilling formula needs spill=True: {formula}")
        if spill:
            got = self.values.get(key)
            spill = len(got) if isinstance(got, list) and got else (spill if spill is not True else 1)
        n = self.rows_for(label, 50)
        ws.merge_range(r, 1, r, 4, label, self.f(text_wrap=True))
        ws.write_blank(r, 5, None, self.nf(kind, bg_color=YELLOW, border=1, border_color="#C9B458"))
        # ---- answer
        val = tk["ans"] if "ans" in tk else self.values.get(key)
        if spill:
            shown = val if isinstance(val, str) else ", ".join(_fmt_plain(v, kind) for v in (val or []))
            ws.write_string(r, 6, shown, self.f(italic=True, bg_color=GREY, font_color="#333333", border=1, text_wrap=True))
            n = max(n, self.rows_for(shown, 26))
        elif isinstance(val, str) and val.startswith("#"):
            ws.write_string(r, 6, val, self.f(italic=True, bg_color=GREY, font_color="#333333", border=1, align="right"))
        else:
            self.write_value(ws, r, 6, val, kind, italic=True, bg_color=GREY, font_color="#333333", border=1)
        ws.set_row(r, 15 * n + 2, None, {"collapsed": True} if formula and not (spill and spill > 1) else {})
        r += 1
        if spill and spill > 1:                          # empty rows for the live spill under the yellow cell
            for j in range(spill - 1):
                ws.set_row(r, 15, None, {"collapsed": True} if j == spill - 2 else {})
                r += 1
        if not formula:
            return r
        # ---- hidden finished copy
        hid = {"level": 1, "hidden": True}
        ws.merge_range(r, 1, r, 4, "Finished (live):", self.f(italic=True, font_color="#777777", align="right"))
        ws.write_string(r, 6, formula, self.f(font_name="Consolas", font_size=10, font_color="#555555"))
        if spill:
            vals = val if isinstance(val, list) else []
            k = max(spill, 1)
            if self.scratch:
                ws.write_formula(r, 5, f"=SPILLPACK({formula[1:]})", self.nf("gen"))
                self.targets.append((key, sh, xl_rowcol_to_cell(r, 5), formula, k))
            else:
                first = vals[0] if vals else 0
                ws.write_dynamic_array_formula(r, 5, r + k - 1, 5, formula, self.nf(kind), _cached(first))
                for j in range(1, k):
                    if j < len(vals):
                        self.write_value(ws, r + j, 5, vals[j], kind)
            for j in range(k):
                ws.set_row(r + j, 15, None, hid)
            return r + k
        if self.scratch:
            ws.write_formula(r, 5, formula, self.nf(kind))
            if "ans" not in tk:
                self.targets.append((key, sh, xl_rowcol_to_cell(r, 5), formula, 0))
        else:
            ws.write_formula(r, 5, formula, self.nf(kind), _cached(val))
        ws.set_row(r, 15, None, hid)
        return r + 1

    def result_grid(self, ws, t, r):
        grid = t["result"]
        hid = {"level": 1, "hidden": True}
        ws.set_row(r - 1, None, None, {"collapsed": True})
        ws.merge_range(r, 1, r, 4, t.get("result_label", "Finished result:"), self.f(italic=True, font_color="#777777", align="right"))
        ws.set_row(r, 15, None, hid)
        hdr = [str(x) for x in grid[0]]
        fm = t.get("result_fmts", {})
        for j, v in enumerate(hdr):
            ws.write_string(r, 5 + j, v, self.f(bold=True, font_color="white", bg_color="#6B7F99", border=1))
        for j, v in enumerate(hdr):
            self._need(5 + j, v[:16], "gen")
        for i, row in enumerate(grid[1:], 1):
            for j, v in enumerate(row):
                self._need(5 + j, v, fm.get(hdr[j], "gen"))
                self.write_value(ws, r + i, 5 + j, v, fm.get(hdr[j], "gen"), border=1, border_color="#BBBBBB")
            ws.set_row(r + i, 15, None, hid)
        return r + len(grid)

    def chart(self, ws, sh, c, r, h, ns):
        ctype = c.get("type", "column")
        sub = c.get("subtype")
        ch = self.wb.add_chart({"type": ctype, **({"subtype": sub} if sub else {})})
        names = c.get("names") or [None] * len(c["vals"])
        colors = c.get("colors") or [TEAL, GOLD, NAVY, "#9C4F4F", "#6B8E23"]
        q = f"'{sh}'"
        for k, v in enumerate(c["vals"]):
            nm = names[k] or f"Series {k + 1}"
            if isinstance(nm, str) and re.fullmatch(r"\$?[A-Z]{1,2}\$?\d+", nm):       # series name taken from a cell
                nm = f"={q}!{self._abs(nm)}"
            s = {"values": f"={q}!{self._abs(self.resolve(v, h, ns))}", "name": nm}
            if c.get("cats"):
                s["categories"] = f"={q}!{self._abs(self.resolve(c['cats'], h, ns))}"
            if ctype not in ("pie", "doughnut"):
                s["fill"] = {"color": colors[k % len(colors)]}
                s["line"] = {"color": colors[k % len(colors)], "width": 2.25}
            if ctype == "scatter":
                s["marker"] = {"type": "circle", "size": 7, "fill": {"color": colors[k % len(colors)]},
                               "border": {"color": colors[k % len(colors)]}}
                s.pop("fill", None)
                s["line"] = {"none": True}
            if c.get("labels"):
                s["data_labels"] = {"value": True, **({"percentage": True, "value": False} if c.get("labels") == "pct" else {})}
            if c.get("trend") and k == 0:
                s["trendline"] = {"type": "linear", **({"display_equation": True, "display_r_squared": True} if c.get("trend") == "eq" else {})}
            if c.get("y2") and k in c["y2"]:
                s["y2_axis"] = True
            ch.add_series(s)
        if c.get("combo"):
            l2 = self.wb.add_chart({"type": "line"})
            v = c["combo"]
            l2.add_series({"values": f"={q}!{self._abs(self.resolve(v['vals'], h, ns))}",
                           "categories": f"={q}!{self._abs(self.resolve(c['cats'], h, ns))}",
                           "name": v.get("name", "Line"), "y2_axis": v.get("y2", True), "line": {"color": GOLD, "width": 2.5},
                           "marker": {"type": "circle", "size": 6, "fill": {"color": GOLD}, "border": {"color": GOLD}}})
            ch.combine(l2)
        ch.set_title({"name": f"={q}!{self._abs(c['title_ref'])}" if c.get("title_ref") else c.get("title", ""), "name_font": {"size": 12, "bold": True, "color": NAVY}})
        if ctype not in ("pie", "doughnut"):
            ch.set_x_axis({"name": c.get("x_title"), "num_font": {"size": 9}})
            ch.set_y_axis({"name": c.get("y_title"), "num_font": {"size": 9}, "major_gridlines": {"visible": True, "line": {"color": "#E3E3E3"}},
                           **({"num_format": c["y_fmt"]} if c.get("y_fmt") else {})})
            if c.get("y_fmt") and not valid_num_format(c["y_fmt"]):
                raise ValueError(f"invalid chart number format {c['y_fmt']!r}")
            if c.get("combo") and c["combo"].get("y2", True):
                ch.set_y2_axis({"name": c["combo"].get("axis")})
        if len(c["vals"]) == 1 and ctype not in ("pie", "doughnut") and not c.get("legend") and not c.get("combo"):
            ch.set_legend({"none": True})
        else:
            ch.set_legend({"position": "bottom"})
        ch.set_size({"width": c.get("width", 560), "height": c.get("height", 280)})
        ws.insert_chart(r, 1, ch, {"x_offset": 4, "y_offset": 6, "object_position": 1})
        rows = int(c.get("height", 280) / 20) + 2
        return r + rows

    @staticmethod
    def _abs(rng):
        def a(m):
            return f"${m.group(1)}${m.group(2)}"
        return re.sub(r"\$?([A-Z]{1,3})\$?(\d+)", a, rng)


class _EmptyStr(str):
    """An empty cached formula result that xlsxwriter writes as t="str" (a bare <v></v> makes Excel repair the file)."""
    def __eq__(self, other):
        return False if type(other) is str and other == "" else str.__eq__(self, other)

    __hash__ = str.__hash__


def _cached(v):
    if v is None:
        return 0
    if isinstance(v, str) and v == "":
        return _EmptyStr("")
    if isinstance(v, bool):
        return v
    if _is_date(v):
        base = dt.datetime(1899, 12, 30)
        d = v if isinstance(v, dt.datetime) else dt.datetime(v.year, v.month, v.day)
        return (d - base).total_seconds() / 86400
    return v


def _fmt_text(v, kind):
    """A number as it reads in a sentence."""
    if isinstance(v, bool):
        return "TRUE" if v else "FALSE"
    if kind == "date" and isinstance(v, (int, float)):
        v = dt.date(1899, 12, 30) + dt.timedelta(days=int(v))
    if _is_date(v):
        return f"{v.day} {v:%B %Y}"
    if not isinstance(v, (int, float)):
        return str(v)
    if kind in ("pct", "pct0"):
        sign, v = ("−", -v) if v < 0 else ("", v)
        return sign + (f"{v:.0%}" if kind == "pct0" or round(v * 100, 1).is_integer() else f"{v:.1%}")
    if kind == "naira":
        return ("−" if v < 0 else "") + f"₦{abs(v):,.0f}"
    if kind == "naira2":
        return f"₦{v:,.2f}"
    for k, d in (("dec0", 0), ("dec1", 1), ("dec2", 2), ("dec3", 3), ("dec4", 4)):
        if kind == k:
            return f"{v:,.{d}f}"
    if float(v).is_integer():
        return f"{int(v):,}"
    return f"{v:,.2f}"


def _fmt_plain(v, kind):
    if isinstance(v, float):
        if kind == "pct":
            return f"{v:.1%}"
        if v.is_integer():
            return f"{int(v):,}" if kind in ("int", "naira") else str(int(v))
        return f"{v:,.2f}"
    if isinstance(v, int) and not isinstance(v, bool):
        return f"{v:,}" if kind in ("int", "naira") else str(v)
    return str(v)


# ---------------------------------------------------------------------- evaluation with pycel
def evaluate(path, targets):
    """Calculate every finished formula of the scratch workbook with pycel (same engine as verify_xlsx.py)."""
    import logging
    import warnings
    warnings.filterwarnings("ignore")
    logging.disable(logging.CRITICAL)
    import openpyxl
    from pycel import ExcelCompiler
    import pycel.lib.text as _pt
    from verify_xlsx import table_map, translate
    if not getattr(_pt, "_eteh_trim", False):
        class _Trim:
            def __init__(self, rx):
                self.rx = rx

            def sub(self, repl, text, *a, **k):
                return self.rx.sub(repl, text, *a, **k).strip(" ")
        _pt.RE_MULTI_SPACE = _Trim(_pt.RE_MULTI_SPACE)
        _pt._eteh_trim = True
    wb = openpyxl.load_workbook(path)
    T_ = table_map(wb)
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for cell in row:
                v = cell.value
                if cell.data_type == "f" and isinstance(v, str) and v.startswith("="):
                    cell.value = translate(v, T_, ws.title, cell.row, cell.column)
                elif hasattr(v, "text") and str(getattr(v, "text", "")).startswith("="):
                    cell.value = translate(v.text, T_, ws.title, cell.row, cell.column)
        for k in list(ws.tables.keys()):
            del ws.tables[k]
    tmp = tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False).name
    wb.save(tmp)
    xc = ExcelCompiler(filename=tmp, plugins=["pycel_plugin"])
    out, fails = {}, []
    for key, sh, cell, formula, spill in targets:
        try:
            v = xc.evaluate(f"'{sh}'!{cell}")
            if spill:
                arr = json.loads(v)
                v = [row[0] for row in arr]
            if hasattr(v, "item"):
                v = v.item()
            if isinstance(v, str) and v.startswith("#") and v not in ("#N/A",) and "err_ok" not in key:
                fails.append((key, formula, v))
            out[key] = v
        except Exception as e:  # noqa: BLE001
            xc.graph_todos, xc.range_todos = [], []
            fails.append((key, formula, f"{type(e).__name__}: {str(e)[-160:]}"))
    os.unlink(tmp)
    return out, fails


def _fix_bool_arrays(path):
    """xlsxwriter caches a TRUE/FALSE result of an array / dynamic-array formula as <v>True</v> in a numeric cell,
    which Excel reports as corrupt. Rewrite those cells as proper boolean cells (t="b", 1/0)."""
    import shutil
    import zipfile
    rx = re.compile(r'<c ((?:(?!t=)[^>])*?)>(<f t="array"[^>]*>[^<]*</f>)<v>(True|False)</v></c>')
    tmp = path + ".tmp"
    n = 0
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename.startswith("xl/worksheets/sheet"):
                txt, k = rx.subn(lambda m: f'<c {m.group(1)} t="b">{m.group(2)}<v>{1 if m.group(3) == "True" else 0}</v></c>', data.decode("utf-8"))
                if k:
                    n += k
                    data = txt.encode("utf-8")
            zout.writestr(item, data)
    shutil.move(tmp, path)
    return n


def build_book(path, week, title, modules, allow_errors=()):
    tmp = tempfile.NamedTemporaryFile(suffix=".xlsx", delete=False).name
    r1 = _Render(tmp, week, title, modules, scratch=True)
    r1.build()
    vals, fails = evaluate(tmp, r1.targets)
    os.unlink(tmp)
    fails = [f for f in fails if f[0] not in allow_errors]
    r2 = _Render(path, week, title, modules, values=vals)
    r2.build()
    _fix_bool_arrays(path)
    n_topics = sum(len(m["topics"]) for m in modules)
    n_live = sum(1 for x in r1.targets if "~L" in x[0])
    n_tasks = len(r1.targets) - n_live
    n_blocks = sum(len(t.get("live") or []) for m in modules for t in m["topics"])
    print(f"{os.path.basename(path)}: {len(modules)} sheets, {n_topics} topics, {n_tasks} calculated tasks, "
          f"{n_blocks} interactive blocks ({n_live} live formulas), {len(fails)} problems")
    for f in fails:
        print("   PROBLEM", f)
    return vals, fails
