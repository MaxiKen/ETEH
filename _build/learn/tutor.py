"""Tutor sections for the learner workbooks (Edition 3.5).

Every module sheet of a Section Examples workbook has two parts:

    TUTOR SECTION    (top)    for every mini-section of the module: a short note, the data it uses, numbered steps and a
                              worked solution with live formulas (plus tables / charts where they help). The tutor teaches
                              the slides from it.
    STUDENT SECTION  (below)  the module's questions, then "practice tables": the tutor's 'your turn' tasks, solved in
                              class by following the worked examples on the same tables.

The tutor blocks are written with the edition-3 block API (w1x.ModuleSheet on top of xlhelp.Sheet), so the content files
in learn/tut/ read the same as before:  m.topic(tag, title, note) › m.steps([...]) › m.worked([...]) › m.ex(...)
The writer below is that API bound to the learner sheet (lkit.LSheet):

  * tutor blocks (topic, steps, worked, tables, charts ...) are written at once, at the top of the sheet;
  * 'your turn' items (ex, ex_text, ex_open, do) and practice tables (wrapped in @m.later) are *deferred* and replayed
    by LSheet.finish() at the end of the student section, numbered on from the module's questions. Number answers get
    a live formula on the Solutions sheet (checked like every other question); word answers are checked literally.
"""
from __future__ import annotations

import re

from xlsxwriter.utility import xl_rowcol_to_cell

import w1x
from w1x import ModuleSheet, _lines
from xlhelp import LAST_COL, Sheet

# ---------------------------------------------------------------- factory used by the content files
def module_sheet(xb, name, title=None, subtitle=None, topics=None):
    """Stand-in for w1x.ModuleSheet(b, name, ...): returns the tutor writer of the learner sheet called `name`."""
    lb = xb.lbook
    for ls in lb.modules:
        if ls.name == name:
            return ls.tutor()
    raise KeyError(f"no module sheet called {name!r} (sheets: {[m.name for m in lb.modules]})")


ModuleSheetFactory = module_sheet


class TSheet(Sheet):
    """xlhelp.Sheet bound to an existing learner worksheet (no new sheet, no header rows)."""

    def __init__(self, xb, ls):   # noqa: D107  (Sheet.__init__ would add a worksheet)
        self.b, self.F, self.ws, self.name, self.r = xb, xb.F, ls.ws, ls.name, ls.r

    def table(self, df, name, fmts=None, c0=1, style="Table Style Medium 2", calc=None, total=None, widths=None,
              autofilter=True):
        # column widths are fixed by the sheet's 12-column grid: ignore per-table widths
        return super().table(df, name, fmts=fmts, c0=c0, style=style, calc=calc, total=total, widths=None,
                             autofilter=autofilter)


# a cell / range reference that is not already tied to a sheet, a table or a function name
_REF = re.compile(r"(?<![A-Za-z0-9_!:$.\]'])(\$?[A-Z]{1,3}\$?[0-9]+(?::\$?[A-Z]{1,3}\$?[0-9]+)?)(?![A-Za-z0-9_(!\[])")
_SPLIT = re.compile(r'("(?:[^"]|"")*"|\[(?:[^\[\]]|\[[^\[\]]*\])*\])')


def qualify(fx, sheet):
    """Prefix bare cell references with the module sheet, so a formula still works on the Solutions sheet."""
    if not isinstance(fx, str):
        return fx
    parts = _SPLIT.split(fx)
    return "".join(p if k % 2 else _REF.sub(lambda m: f"'{sheet}'!{m.group(1)}", p) for k, p in enumerate(parts))


class _KeyList(list):
    """m.key_txt.append((n, tag, text)) inside a practice table: the text becomes that table's answer on the Solutions sheet."""

    def __init__(self, t):
        super().__init__()
        self.t = t

    def append(self, item):
        n, _tag, text = item
        for row in reversed(self.t.L.b.sol_rows):
            if row["sheet"] == self.t.L.name and row["qid"] == f"Q{n}":
                row["answer"] = text
                break
        super().append(item)


def _py(v):
    return v.item() if hasattr(v, "item") else v


class Tutor(ModuleSheet):
    def __init__(self, ls):   # noqa: D107  (ModuleSheet.__init__ would add a sheet)
        self.L = ls
        xb = ls.b.xb
        self.b, self.F, self.ws = xb, xb.F, ls.ws
        self.s = TSheet(xb, ls)
        self.tag, self.title = "", ""
        self.checks, self.key_num = [], []
        self.key_txt = _KeyList(self)
        self.in_later = False
        self._quiet = False
        f = xb.wb.add_format
        if not hasattr(xb, "_w1fmt"):
            base = {"font_name": "Calibri", "font_size": 10, "valign": "top"}
            xb._w1fmt = {
                "num": f({**base, "bold": True, "font_color": "white", "bg_color": "#13807A", "align": "center"}),
                "step": f({**base, "text_wrap": True, "border": 1, "border_color": "#D5DEE6"}),
                "exid": f({**base, "bold": True, "font_color": "#0B2545", "bg_color": "#E0A526", "align": "center", "border": 1}),
                "task": f({**base, "text_wrap": True, "border": 1, "border_color": "#BBBBBB"}),
                "in": f({**base, "bg_color": "#FFFFFF", "border": 2, "border_color": "#E0A526", "text_wrap": True}),
                "chk": f({**base, "bold": True, "font_color": "#1B5E20", "text_wrap": True, "border": 1, "border_color": "#BBBBBB"}),
                "see": f({**base, "italic": True, "text_wrap": True, "font_color": "#555555", "border": 1,
                          "border_color": "#D5DEE6"}),
                "ds": f({**base, "text_wrap": True, "bg_color": "#F2F2F2", "border": 1, "border_color": "#BBBBBB"}),
                "sub": f({**base, "bold": True, "font_color": "#0B2545", "bg_color": "#FFF4C2", "border": 1,
                          "border_color": "#E0A526", "text_wrap": True}),
            }
        self.X = xb._w1fmt

    # the learner sheet owns the question numbers
    @property
    def n(self):
        return self.L.n

    @n.setter
    def n(self, v):
        if not self._quiet and v > self.L.n:
            if not self.in_later:
                raise RuntimeError(f"{self.L.name} {self.tag}: a practice table outside @m.later (it would sit in the tutor section)")
            self.L.n = v
            self.L.table_row_sol(self.s.r, f"Practice table: {self.tag} {self.title}",
                                 "Self-checking: the Check cell beside each entry turns to ✓ when it is right.",
                                 f"Follow the tutor's worked example for {self.tag} on this sheet.")
            return
        self.L.n = v

    # ------------------------------------------------------------ tutor blocks
    def topic(self, tag, title, what=None):
        w1x.COVERED.extend(w1x.expand(tag))
        self.tag, self.title = tag, title
        self.s.band(tag, title)
        if what:
            self.s.para(what, "text")
        self.L.practice.append(("topic", tag, title))

    def turn(self, label="Your turn"):
        """'Your turn' moves to the student section."""

    def finish(self):
        """No answer key on the sheet: the answers are on the Solutions sheet."""

    def close(self):
        self.s.r += 1
        self.L.r = self.s.r
        self.L._qhdr = False

    # ------------------------------------------------------------ deferred student items
    def _q(self, item):
        rules = getattr(self.L.b, "practice_rules", None)
        if rules is not None and item[0] != "fn":
            item = rules(self.L.code, item)
            if item is None:
                return
        if self.in_later:            # inside a practice table that is being drawn: write it now
            self.L.r = self.s.r
            emit(self.L, self, item)
            self.s.r = self.L.r
        else:
            self.L.practice.append(item)

    def ex(self, task, formula, cached, fmt="gen", tol=None, short=None):
        self._q(("num", self.tag, task, formula, _py(cached), fmt, tol, short))

    def ex_text(self, task, answer, formula=None, short=None, alts=()):
        self._q(("text", self.tag, task, answer, formula, tuple(alts)))

    def ex_mc(self, task, options, answer, how=None):
        """Multiple choice (answer = A/B/C/D)."""
        self._q(("mc", self.tag, task, list(options), answer, how))

    def ex_pick(self, task, choices, answer, how=None):
        """Pick one word from a drop-down list."""
        self._q(("pick", self.tag, task, list(choices), answer, how))

    def ex_open(self, task, model):
        self._q(("open", self.tag, task, model))

    def do(self, items, label="Do it in Excel"):
        self._q(("do", self.tag, list(items), label))

    def later(self, fn):
        """Decorator: a practice table written directly on the sheet; it is drawn in the student section."""
        self.L.practice.append(("fn", self.tag, fn, self.title))
        return fn

    def _task(self, task, short=None):
        self._quiet = True
        self.n += 1
        self._quiet = False
        r = self.s.r
        F = self.L.b.F
        self.ws.write(r, 1, f"Q{self.n}", F["qno"])
        self.ws.merge_range(r, 2, r, 7, task, F["q"])
        self.ws.set_row(r, 14 * max(_lines(task, 80), 1) + 4)
        return r

    def ex_formula_live(self, task, check_formula, cached_msg, short=None, key=None):
        if not self.in_later:
            raise RuntimeError(f"{self.L.name} {self.tag}: ex_formula_live outside @m.later")
        r = self._task(task)
        self.ws.write_blank(r, 8, None, self.X["in"])
        self.ws.merge_range(r, 9, r, LAST_COL, "", self.X["chk"])
        self.ws.write_formula(r, 9, check_formula, self.X["chk"], cached_msg)
        self.L.kinds.append("table")
        self.L.b.sol_rows.append(dict(sheet=self.L.name, code=self.L.code, title=self.L.title, qid=f"Q{self.n}", qtext=task,
                                      answer=key or "Self-checking: the cell beside it shows ✓ when the task is done correctly.",
                                      how=f"Follow the tutor's steps for {self.tag} on this sheet.", formula=None, value=None,
                                      fmt="gen", kind="table", row=r, cell=xl_rowcol_to_cell(r, 8), check=None, tol=None,
                                      sheet_obj=self.L, dynamic=False))
        self.s.r += 1


# ---------------------------------------------------------------- replay in the student section
_OLD_TOL = {"pct": 0.0006, "pct0": 0.0006, "pct2": 0.0006, "dec1": 0.06, "dec2": 0.06}


def _how(tag, formula=None):
    h = f"Follow the tutor's worked example {tag} on this sheet."
    if formula and len(str(formula)) <= 110:
        h += f" Worked out with {formula}"
    return h


def replay(ls):
    t = ls.tutor_obj
    items, ls.practice = ls.practice, []
    if not any(it[0] != "topic" for it in items):
        return
    ls.r += 1
    ls.part("Practice tables · your turn on the tutor's worked examples")
    ls.note("Each block below belongs to the tutor-section topic with the same tag. Look back at its steps and worked "
            "solution, use the same table, and type your answer in the white cell with the gold border.")
    head = None
    F, X = ls.b.F, t.X
    for it in items:
        kind = it[0]
        if kind == "topic":
            head = it
            continue
        if head:
            ls.ws.write(ls.r, 1, head[1], t.b.F["tag"])
            ls.ws.merge_range(ls.r, 2, ls.r, ls.L["last"], f"{head[2]}  (tutor example {head[1]} above)", X["sub"])
            ls.ws.set_row(ls.r, 16)
            ls.r += 1
            ls._qhdr = False
            head = None
        emit(ls, t, it)
    ls.r += 1


def emit(ls, t, it):
    kind = it[0]
    if kind == "num":
        _, tag, task, formula, cached, fmt, tol, short = it
        if tol is None:
            tol = _OLD_TOL.get(fmt, 0.5)
        ls.num(task, qualify(formula, ls.name), cached, _how(tag, formula), fmt=fmt, tol=tol)
    elif kind == "text":
        _, tag, task, answer, formula, alts = it
        ls.short(task, str(answer), _how(tag), alts=alts)
    elif kind == "mc":
        _, tag, task, options, answer, how = it
        ls.mc(task, options, answer, how or _how(tag))
    elif kind == "pick":
        _, tag, task, choices, answer, how = it
        ls.pick(task, choices, answer, how or _how(tag))
    elif kind == "open":
        _, tag, task, model = it
        ls.open(task, model)
    elif kind == "do":
        _, tag, rows, label = it
        _checklist(ls, t, tag, rows)
    elif kind == "fn":
        _, tag, fn, title = it
        t.tag, t.title = tag, title
        t.s.r = ls.r
        t.in_later = True
        fn()
        t.in_later = False
        ls.r = t.s.r
        ls._qhdr = False


def _checklist(ls, t, tag, rows):
    F, X, ws = ls.b.F, t.X, ls.ws
    ws.write(ls.r, 1, "Q", F["hdr"])
    ws.merge_range(ls.r, 2, ls.r, 7, "Do this in Excel", F["hdr"])
    ws.write(ls.r, 8, "Done?", F["hdr"])
    ws.merge_range(ls.r, 9, ls.r, LAST_COL, "What you should see", F["hdr"])
    ls.r += 1
    for ins, see in rows:
        ls.n += 1
        ws.write(ls.r, 1, f"Q{ls.n}", F["qno"])
        ws.merge_range(ls.r, 2, ls.r, 7, ins, F["q"])
        ws.write_blank(ls.r, 8, None, X["in"])
        ws.data_validation(ls.r, 8, ls.r, 8, {"validate": "list", "source": ["Done", "Not yet"]})
        ws.merge_range(ls.r, 9, ls.r, LAST_COL, see, X["see"])
        ws.set_row(ls.r, 14 * max(_lines(ins, 80), _lines(see, 58)) + 4)
        ls.table_row_sol(ls.r, ins, "Done: " + see, f"Follow the tutor's steps for {tag} on this sheet.", kind="check")
        ls.r += 1
    ls._qhdr = False
