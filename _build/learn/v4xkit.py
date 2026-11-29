"""Edition 4 · generic 'more practice' kit for the Kit.extras hook (Weeks 2 and 3).

A drill = one extra PRACTICAL (numbered steps the tutor does live), one worked row (a live formula on real data) and a run
of YOUR TURN questions that repeat the same steps with one thing changed. Formulas already used anywhere earlier in the
week (k.fxseen) are skipped, so no extra question repeats or gives away another formula.
"""
from __future__ import annotations

import json
import math
import os
import re

import pandas as pd


def practical(m, title, steps):
    m.steps(steps, label="PRACTICAL  ·  " + title + "  (the tutor does it live; everyone follows along)")


def _py(v):
    if hasattr(v, "item"):
        v = v.item()
    if isinstance(v, float) and v.is_integer():
        return int(v)
    return v


SHORT: list = []
_RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fxres")


def reserve(k, week):
    """Load the formulas the base week uses anywhere (saved by the last build) so extras never repeat a later one."""
    p = os.path.join(_RES, f"fx_reserved_w{week}.json")
    if os.path.exists(p):
        k.fxseen.update(json.load(open(p)))


def save(k, week):
    """Save the base formulas; returns True when they changed (then build once more)."""
    p = os.path.join(_RES, f"fx_reserved_w{week}.json")
    old = set(json.load(open(p))) if os.path.exists(p) else None
    json.dump(sorted(k.fxbase), open(p, "w"), indent=0)
    return old != k.fxbase


class XK:
    def __init__(self, TB, FILL=None):
        self.TB = TB
        self.FILL = FILL or {}

    # ------------------------------------------------------------------ formula builders
    @staticmethod
    def rhs(op, v):
        if isinstance(v, pd.Timestamp):
            return f'"{op}"&DATE({v.year},{v.month},{v.day})'
        if isinstance(v, str):
            return f'"{v}"' if op == "=" else f'"{op}{v}"'
        return str(v) if op == "=" else f'"{op}{v}"'

    @staticmethod
    def mask(df, crits):
        mk = pd.Series(True, index=df.index)
        for c in crits:
            col, op, v = c if len(c) == 3 else (c[0], "=", c[1])
            s = df[col]
            if s.dtype == object or str(s.dtype).startswith("str"):
                s = s.where(s.notna(), "")
            if op == "=" and isinstance(v, str) and ("*" in v or "?" in v):
                rx = "^" + re.escape(v).replace(r"\*", ".*").replace(r"\?", ".") + "$"
                mk &= s.astype(str).str.match(rx, case=False)
            elif op == "=" and isinstance(v, str):
                mk &= s.astype(str).str.lower() == v.lower()
            elif op == "<>":
                mk &= s.astype(str).str.lower() != str(v).lower()
            else:
                mk &= {"=": s == v, ">=": s >= v, "<=": s <= v, "<": s < v, ">": s > v}[op]
        return mk

    def fx(self, func, t, crits, col=None, rnd=None):
        df = self.TB[t]
        parts = []
        for c in crits:
            cc, op, v = c if len(c) == 3 else (c[0], "=", c[1])
            parts.append(f"{t}[{cc}],{self.rhs(op, v)}")
        sub = df[self.mask(df, crits)]
        if func in ("COUNTIF", "SUMIF"):
            assert len(crits) == 1
            if func == "COUNTIF":
                f, val = f"=COUNTIF({parts[0]})", len(sub)
            else:
                if sub.empty:
                    return None
                f, val = f"=SUMIF({parts[0]},{t}[{col}])", pd.to_numeric(sub[col]).sum()
        elif func == "COUNTIFS":
            f, val = f"=COUNTIFS({','.join(parts)})", len(sub)
        else:
            if sub.empty:
                return None
            f = f"={func}({t}[{col}],{','.join(parts)})"
            s = pd.to_numeric(sub[col])
            val = {"SUMIFS": s.sum(), "AVERAGEIFS": s.mean(), "MAXIFS": s.max(), "MINIFS": s.min()}[func]
        if rnd is not None:
            f, val = f"=ROUND({f[1:]},{rnd})", round(float(val), rnd)
        return f, _py(val)

    # ------------------------------------------------------------------ drills
    def drill(self, m, k, title, steps, t, func, var, values, text, fixed=(), col=None, fmt="int", n=6, why=None,
              rnd=None, wnote="", data=None, nw=1):
        """var = column (equality) or (column, op); values vary; text = question wording with {v}."""
        out, used = [], set()
        for v in values:
            if isinstance(var, list):
                cr = [(c, "=", x) for c, x in zip(var, v)]
            else:
                vc, vop = (var, "=") if isinstance(var, str) else var
                cr = [(vc, vop, v)]
            r = self.fx(func, t, cr + list(fixed), col, rnd)
            if not r or r[0] in k.fxseen or r[0] in used:
                continue
            if isinstance(r[1], float) and math.isnan(r[1]):
                continue
            used.add(r[0])
            out.append((v, *r))
            if len(out) >= n:
                break
        vc0 = var if isinstance(var, str) else (var[0] if isinstance(var, tuple) else None)
        fixcols = {c[0] for c in fixed}
        fills = []
        if len(out) < n and vc0 and not isinstance(var, list) and func not in ("COUNTIF", "SUMIF"):
            fills = [fc for fc in self.FILL.get(t, []) if fc[0] != vc0 and fc[0] not in fixcols]
        for fc in fills:
            for v in values:
                if len(out) >= n:
                    break
                vop = "=" if isinstance(var, str) else var[1]
                r = self.fx(func, t, [(vc0, vop, v), fc], col, rnd)
                if not r or r[0] in k.fxseen or r[0] in used or (isinstance(r[1], float) and math.isnan(r[1])) or r[1] == 0:
                    continue
                used.add(r[0])
                out.append((v, *r, fc))
            if len(out) >= n:
                break
        if len(out) < nw + 5:
            SHORT.append((m.tag, len(out) - nw))
        if len(out) < 2:
            return out
        practical(m, title, steps)
        vname = vc0 or "the key"
        meas = {"COUNTIFS": f"rows in {t}", "COUNTIF": f"rows in {t}", "SUMIF": f"total {col} in {t}", "SUMIFS": f"total {col} in {t}", "AVERAGEIFS": f"average {col} in {t}",
                "MAXIFS": f"largest {col} in {t}", "MINIFS": f"smallest {col} in {t}"}[func]

        def say(o):
            if len(o) == 3:
                return "Same steps: " + text.format(v=_lab(o[0])) + "."
            fc = o[3] if len(o[3]) == 3 else (o[3][0], "=", o[3][1])
            vop = "is" if isinstance(var, str) or var[1] == "=" else var[1]
            return (f"Same steps with a second filter: {meas} where {vname} {vop} {_lab(o[0])} and {fc[0]} "
                    f"{'is' if fc[1] == '=' else fc[1]} {_lab(fc[2])}.")
        nw = min(nw, len(out) - 1)
        m.worked([(say(o)[len("Same steps: "):-1] if len(o) == 3 else say(o)[len("Same steps with a second filter: "):], o[1], o[2], fmt,
                   wnote if i == 0 else "same formula, one value changed") for i, o in enumerate(out[:nw])],
                 label="Worked example: the practical's answer, checked live")
        out = out[nw - 1:]
        if len(out) > 2 and len(out[-1]) == 4:
            o = out.pop()
            m.worked([(say(o)[len("Same steps with a second filter: "):], o[1], o[2], fmt, "two criteria: add one more range/value pair")],
                     label="Worked example: the same formula with a second filter")
        for o in out[1:]:
            m.num(say(o), o[2], why or f"{func} with the changed value.", fmt=fmt, formula=o[1], data=data or t)
        return out

    def rows(self, m, k, title, steps, items, fmt="int", why="Same formula, one thing changed.", data=None, nw=1):
        """items: (text, formula, value[, fmt]). The first nw unused ones are worked rows, the rest questions."""
        keep = []
        for it in items:
            if it[1] in k.fxseen or any(it[1] == x[1] for x in keep):
                continue
            keep.append(it)
        if len(keep) <= nw:
            SHORT.append((m.tag, 0))
            return keep
        practical(m, title, steps)
        nw = min(nw, len(keep) - 1)
        m.worked([(it[0][0].upper() + it[0][1:], it[1], it[2], ("gen" if (it[3] if len(it) > 3 else fmt) == "text" else
                                                                (it[3] if len(it) > 3 else fmt)), "")
                  for it in keep[:nw]], label="Worked example: the practical's answer, checked live")
        def dref(fx):
            hits = [(fx.find(t), t) for t in self.TB if re.search(rf"\b{t}\b", fx)]
            return data or (min(hits)[1] if hits else None)
        for it in keep[nw:]:
            f_ = it[3] if len(it) > 3 else fmt
            if f_ == "text":
                m.short("Same steps: " + it[0] + ". Type the text you get.", it[2], f"{why} Formula: {it[1]}", data=dref(it[1]))
            else:
                m.num("Same steps: " + it[0] + ".", it[2], why, fmt=f_, formula=it[1], data=dref(it[1]))
        if len(keep) - nw < 5:
            SHORT.append((m.tag, len(keep) - nw))
        return keep


def _lab(v):
    if isinstance(v, tuple):
        return ", ".join(_lab(x) for x in v)
    if isinstance(v, pd.Timestamp):
        return v.strftime("%d %b %Y")
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v)
