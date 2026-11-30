"""Helpers for INTERACTIVE blocks (pkit live=[...]).

A grid is a list of rows starting in column B. A cell is a value, a formula string ("=..."), or one of the dicts below.
Inside formulas, steps and conditional formats, @C3 means column C, row 3 of the grid; data-block tokens such as
{Sales:} or {2:Store:} also work (they point at the topic's own tables).

Roles: input = blue cell the tutor changes; hl = red cell to correct; typed = orange typed value (no formula);
out = green live formula; head = header; label = bold text; note = grey italic; cell = plain bordered."""


def IN(v, fmt="gen", **k):
    return dict(v=v, role="input", fmt=fmt, **k)


def HL(v, fmt="gen", **k):
    return dict(v=v, role="hl", fmt=fmt, **k)


def TY(v, fmt="gen", **k):
    return dict(v=v, role="typed", fmt=fmt, **k)


def OUT(f, fmt="gen", **k):
    return dict(v=f, role="out", fmt=fmt, **k)


def H(t, **k):
    return dict(v=t, role="head", **k)


def L(t, **k):
    return dict(v=t, role="label", **k)


def N(t, **k):
    return dict(v=t, role="note", **k)


def C(v, fmt="gen", **k):
    return dict(v=v, role="cell", fmt=fmt, **k)


def LV(title, grid=None, steps=(), **kw):
    return dict(title=title, grid=grid or [], steps=list(steps), **kw)


def frame(df, fmts=None, roles=None, hl=(), cols=None):
    """DataFrame -> grid rows (header + data). roles={col: role}; hl={(row_index, col)} -> red cells."""
    fmts, roles = fmts or {}, roles or {}
    cols = cols or list(df.columns)
    out = [[H(c) for c in cols]]
    for i, rec in enumerate(df[cols].itertuples(index=False)):
        row = []
        for c, v in zip(cols, rec):
            v = v.item() if hasattr(v, "item") else v
            role = "hl" if (i, c) in hl else roles.get(c, "cell")
            row.append(dict(v=v, role=role, fmt=fmts.get(c, "gen")))
        out.append(row)
    return out


def BAR(f, **k):
    return dict(v=f, role="bar", **k)


def ng(x):
    return ("−" if x < 0 else "") + f"₦{abs(x):,.0f}"


def n0(x):
    return f"{x:,.0f}"
