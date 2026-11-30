"""Teaching diagrams for the Tutor Practicals, drawn with matplotlib and inserted as pictures.

A topic asks for a picture with  pic=P.flow([...], "title")  (or a list of them). Each helper below returns a
plain spec tuple; pkit calls render(spec) at build time, which draws the PNG once into _pics/ (cached by content)
and returns (path, width_px, height_px).

Kinds: flow, cycle, compare, path, stack, venn, sheet, before_after, schema, cards, tree, formula, matrix,
       normal, hist, box, scatter, line, bars, pie, waterfall, funnel, treemap, sparks.
"""
from __future__ import annotations

import hashlib
import math
import os
import textwrap

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "_pics")
DPI = 100
W = 9.0                                  # inches -> 900 px wide

TEAL, NAVY, GOLD = "#0E6E6E", "#1F3A5F", "#C9A227"
LTEAL, LNAVY, LGOLD = "#DDEFEF", "#E3E9F2", "#FBF1D3"
RED, LRED, GREEN, LGREEN = "#B03A2E", "#FCE4E4", "#3D7A2A", "#E6F2DF"
GREYT, LGREY = "#555555", "#F2F2F2"
SERIES = [TEAL, GOLD, NAVY, "#9C4F4F", "#6B8E23", "#7A5C99", "#3F8FBF", "#D07A2C"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": "#999999",
                     "axes.spines.top": False, "axes.spines.right": False})


# ---------------------------------------------------------------- spec helpers (what topics call)
def _spec(kind):
    def make(*a, **k):
        return (kind, a, tuple(sorted(k.items())))
    make.__name__ = kind
    return make


KINDS = ["flow", "cycle", "compare", "path", "stack", "venn", "sheet", "before_after", "schema", "cards", "tree",
         "formula", "matrix", "normal", "hist", "box", "scatter", "line", "bars", "pie", "waterfall", "funnel",
         "treemap", "sparks"]
for _k in KINDS:
    globals()[_k] = _spec(_k)


def render(spec):
    """Draw (or reuse) the PNG for a spec. Returns (path, width_px, height_px)."""
    kind, a, k = spec
    key = hashlib.md5(repr(spec).encode()).hexdigest()[:16]
    path = os.path.join(OUT, f"{kind}_{key}.png")
    if not os.path.exists(path):
        os.makedirs(OUT, exist_ok=True)
        import warnings
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            fig = DRAW[kind](*a, **dict(k))
            fig.savefig(path + ".tmp.png", dpi=DPI, facecolor="white")
        os.replace(path + ".tmp.png", path)
        bad = [str(w.message) for w in caught if "missing from font" in str(w.message)]
        if bad:
            os.unlink(path)
            raise ValueError(f"picture {kind}: {bad[0]}")
        plt.close(fig)
        _shrink(path)
    from PIL import Image
    with Image.open(path) as im:
        return path, im.width, im.height


def _shrink(path):
    """Palette PNG: the diagrams use a handful of flat colours, so this cuts the file size by about 3x."""
    try:
        from PIL import Image
        im = Image.open(path).convert("RGB")
        im = im.quantize(colors=96, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        im.save(path, optimize=True)
    except Exception:                       # pragma: no cover - keep the original PNG
        pass


# ---------------------------------------------------------------- drawing basics
def _canvas(h, title=None, sub=None):
    extra = (0.42 if title else 0) + (0.25 if sub else 0)
    fig = plt.figure(figsize=(W, h + extra))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, h + extra)
    ax.axis("off")
    top = h + extra
    if title:
        ax.text(0.15, top - 0.12, title, fontsize=13, fontweight="bold", color=NAVY, va="top")
    if sub:
        ax.text(0.15, top - (0.5 if title else 0.1), sub, fontsize=9.5, color=GREYT, va="top", style="italic")
    return fig, ax


def _plot_canvas(h, title=None, sub=None):
    fig = plt.figure(figsize=(W, h))
    top = 1 - (0.42 / h if title else 0.08 / h) - (0.25 / h if sub else 0)
    ax = fig.add_axes([0.08, 0.16, 0.88, top - 0.2])
    if title:
        fig.text(0.15 / W, 1 - 0.12 / h, title, fontsize=13, fontweight="bold", color=NAVY, va="top")
    if sub:
        fig.text(0.15 / W, 1 - (0.5 if title else 0.1) / h, sub, fontsize=9.5, color=GREYT, va="top", style="italic")
    ax.tick_params(labelsize=9, colors="#444444")
    ax.grid(axis="y", color="#E6E6E6", lw=0.8)
    ax.set_axisbelow(True)
    return fig, ax


def _wrap(text, width_in, fs=10):
    chars = max(6, int(width_in * 72 / (fs * 0.56)))
    out = []
    for part in str(text).split("\n"):
        out.append(textwrap.fill(part, chars) if part else "")
    return "\n".join(out)


def _lines(text):
    return text.count("\n") + 1


def _box(ax, x, y, w, h, fc=LTEAL, ec=TEAL, lw=1.4, r=0.08):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc, ec=ec, lw=lw))


def _arrow(ax, x1, y1, x2, y2, color=GREYT, lw=1.6, rad=0.0, style="-|>"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=14, color=color, lw=lw,
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=2, shrinkB=2))


def _split(item):
    if isinstance(item, (tuple, list)):
        return str(item[0]), (str(item[1]) if len(item) > 1 and item[1] else "")
    return str(item), ""


def _headbody(ax, x, y, w, h, head, body, fc, ec, hc=None, fs=10):
    """Card: coloured header strip with the head, body text underneath."""
    _box(ax, x, y, w, h, fc="white", ec=ec)
    hh = 0.22 + 0.17 * (_lines(_wrap(head, w - 0.15, 10.5)) - 1)
    ax.add_patch(FancyBboxPatch((x, y + h - hh), w, hh, boxstyle="round,pad=0,rounding_size=0.08", fc=hc or ec, ec=ec, lw=1.4))
    ax.text(x + w / 2, y + h - hh / 2, _wrap(head, w - 0.15, 10.5), ha="center", va="center", fontsize=10.5,
            fontweight="bold", color="white")
    if body:
        ax.add_patch(Rectangle((x + 0.02, y + 0.02), w - 0.04, h - hh - 0.02, fc=fc, ec="none"))
        ax.text(x + 0.1, y + h - hh - 0.09, _wrap(body, w - 0.2, fs), ha="left", va="top", fontsize=fs, color="#1A1A1A",
                linespacing=1.25)


# ---------------------------------------------------------------- kinds
def _flow(items, title=None, sub=None, colors=None, foot=None):
    n = len(items)
    gap = 0.38
    bw = (W - 0.3 - gap * (n - 1)) / n
    heads = [_wrap(_split(i)[0], bw - 0.15, 11) for i in items]
    bodies = [_wrap(_split(i)[1], bw - 0.2, 9.5) for i in items]
    hb = max(0.32 + 0.19 * (_lines(h) - 1) + (0.08 + 0.16 * _lines(b) if b else 0) for h, b in zip(heads, bodies))
    hb = max(hb, 0.62)
    h = hb + 0.35 + (0.35 if foot else 0)
    fig, ax = _canvas(h, title, sub)
    y = 0.18 + (0.35 if foot else 0)
    for i, (hd, bd) in enumerate(zip(heads, bodies)):
        x = 0.15 + i * (bw + gap)
        c = (colors or [TEAL, NAVY, GOLD, "#6B8E23", "#9C4F4F", "#7A5C99", "#3F8FBF"])[i % 7] if colors != "mono" else TEAL
        _box(ax, x, y, bw, hb, fc="white", ec=c, lw=2)
        ax.add_patch(Rectangle((x + 0.02, y + hb - 0.08), bw - 0.04, 0.06, fc=c, ec="none"))
        if bd:
            ax.text(x + bw / 2, y + hb - 0.16, hd, ha="center", va="top", fontsize=11, fontweight="bold", color=c)
            ax.text(x + bw / 2, y + hb - 0.24 - 0.19 * _lines(hd), bd, ha="center", va="top", fontsize=9.5, color="#222222",
                    linespacing=1.2)
        else:
            ax.text(x + bw / 2, y + hb / 2 - 0.02, hd, ha="center", va="center", fontsize=11, fontweight="bold", color=c)
        if i < n - 1:
            _arrow(ax, x + bw + 0.03, y + hb / 2, x + bw + gap - 0.03, y + hb / 2, color=GREYT, lw=2)
    if foot:
        ax.text(W / 2, 0.2, foot, ha="center", va="center", fontsize=10, color=NAVY, style="italic")
    return fig


def _cycle(items, title=None, sub=None, centre=None):
    n = len(items)
    h = 3.2
    fig, ax = _canvas(h, title, sub)
    cx, cy, rx, ry = W / 2, h / 2, 2.6, 1.15
    pts = [(cx + rx * math.sin(2 * math.pi * i / n), cy + ry * math.cos(2 * math.pi * i / n)) for i in range(n)]
    bw = min(2.1, 7.5 / max(n - 1, 2))
    for i, (x, y) in enumerate(pts):
        x2, y2 = pts[(i + 1) % n]
        ax.add_patch(FancyArrowPatch((x, y), (x2, y2), arrowstyle="-|>", mutation_scale=16, color="#7F93A6", lw=1.8,
                                     connectionstyle="arc3,rad=-0.25", shrinkA=26, shrinkB=26))
    for i, (x, y) in enumerate(pts):
        hd, bd = _split(items[i])
        txt = _wrap(hd, bw - 0.1, 10.5)
        bh = 0.3 + 0.18 * (_lines(txt) - 1) + (0.17 * _lines(_wrap(bd, bw - 0.1, 9)) if bd else 0)
        c = SERIES[i % len(SERIES)]
        _box(ax, x - bw / 2, y - bh / 2, bw, bh, fc="white", ec=c, lw=2)
        ax.text(x, y + bh / 2 - 0.08, txt, ha="center", va="top", fontsize=10.5, fontweight="bold", color=c)
        if bd:
            ax.text(x, y + bh / 2 - 0.12 - 0.18 * _lines(txt), _wrap(bd, bw - 0.1, 9), ha="center", va="top", fontsize=9)
    if centre:
        ax.text(cx, cy, _wrap(centre, 2.2, 11), ha="center", va="center", fontsize=11, color=NAVY, fontweight="bold")
    return fig


def _compare(left, right, title=None, sub=None, tone="badgood", mid="vs"):
    lh, lb = left[0], left[1]
    rh, rb = right[0], right[1]
    bw = (W - 0.3 - 0.7) / 2
    lb = lb if isinstance(lb, str) else "\n".join("• " + x for x in lb)
    rb = rb if isinstance(rb, str) else "\n".join("• " + x for x in rb)
    lw_, rw_ = _wrap(lb, bw - 0.25, 10), _wrap(rb, bw - 0.25, 10)
    bh = 0.45 + 0.18 * max(_lines(lw_), _lines(rw_)) + 0.15
    fig, ax = _canvas(bh + 0.3, title, sub)
    cl = {"badgood": ((RED, LRED), (GREEN, LGREEN)), "neutral": ((NAVY, LNAVY), (TEAL, LTEAL)),
          "goodbad": ((GREEN, LGREEN), (RED, LRED))}[tone]
    for k, (hd, bd, x) in enumerate(((lh, lw_, 0.15), (rh, rw_, 0.15 + bw + 0.7))):
        ec, fc = cl[k]
        _headbody(ax, x, 0.15, bw, bh, hd, bd, fc, ec)
    ax.text(W / 2, 0.15 + bh / 2, mid, ha="center", va="center", fontsize=13, fontweight="bold", color=GREYT)
    return fig


def _path(clicks, title=None, sub=None, result=None):
    n = len(clicks)
    rw = 2.3 if result else 0
    avail = W - 0.3 - rw - (0.45 if result else 0)
    cw = avail / n
    h = 0.85
    fig, ax = _canvas(h + 0.2, title, sub)
    y0, y1 = 0.2, 0.2 + h
    for i, c in enumerate(clicks):
        x = 0.15 + i * cw
        tip = 0.22
        pts = [(x, y0), (x + cw - tip, y0), (x + cw, (y0 + y1) / 2), (x + cw - tip, y1), (x, y1)]
        if i > 0:
            pts.append((x + tip, (y0 + y1) / 2))
        fc = GOLD if i == n - 1 else (NAVY if i == 0 else TEAL)
        ax.add_patch(Polygon(pts, closed=True, fc=fc, ec="white", lw=2))
        fsz = 10 if len(c) * 0.085 < cw - 0.35 else 9
        ax.text(x + (cw + (tip if i else 0)) / 2 - 0.08, (y0 + y1) / 2, _wrap(c, (cw - 0.45) * 0.85, fsz), ha="center",
                va="center", fontsize=fsz, fontweight="bold", color="white")
    if result:
        x = 0.15 + n * cw + 0.45
        _arrow(ax, x - 0.4, (y0 + y1) / 2, x - 0.05, (y0 + y1) / 2, lw=2)
        _box(ax, x, y0, rw - 0.05, h, fc=LGREY, ec="#999999")
        ax.text(x + (rw - 0.05) / 2, (y0 + y1) / 2, _wrap(result, rw - 0.25, 9.5), ha="center", va="center", fontsize=9.5,
                style="italic", color="#222222")
    return fig


def _stack(levels, title=None, sub=None, pyramid=True):
    n = len(levels)
    lh = 0.5
    h = n * lh + 0.25
    fig, ax = _canvas(h, title, sub)
    base_w, top_w = 4.6, 1.4
    cx = 2.65
    for i, lv in enumerate(levels):                 # i = 0 is the top
        hd, bd = _split(lv)
        yt = h - 0.1 - i * lh
        yb = yt - lh + 0.04
        if pyramid:
            wt = top_w + (base_w - top_w) * i / n
            wb = top_w + (base_w - top_w) * (i + 1) / n
        else:
            wt = wb = base_w
        c = SERIES[i % len(SERIES)]
        ax.add_patch(Polygon([(cx - wb / 2, yb), (cx + wb / 2, yb), (cx + wt / 2, yt), (cx - wt / 2, yt)], fc=c, ec="white", lw=2))
        ax.text(cx, (yt + yb) / 2, _wrap(hd, max(wt, 1.3) - 0.1, 10), ha="center", va="center", fontsize=10, fontweight="bold",
                color="white")
        if bd:
            ax.plot([cx + wb / 2 + 0.05, 5.25], [(yt + yb) / 2] * 2, color="#BBBBBB", lw=1)
            ax.text(5.32, (yt + yb) / 2, _wrap(bd, 3.5, 9.5), va="center", fontsize=9.5, color="#222222")
    return fig


def _venn(kind, left="Left table", right="Right table", title=None, sub=None, note=None):
    h = 2.4
    fig, ax = _canvas(h, title, sub)
    cx1, cx2, cy, r = 2.4, 3.5, h / 2, 0.95
    import numpy as np
    xs, ys = np.meshgrid(np.linspace(cx1 - r, cx2 + r, 500), np.linspace(cy - r, cy + r, 260))
    a = (xs - cx1) ** 2 + (ys - cy) ** 2 <= r * r
    b = (xs - cx2) ** 2 + (ys - cy) ** 2 <= r * r
    sel = {"inner": a & b, "left": a, "right": b, "full": a | b, "leftanti": a & ~b, "rightanti": b & ~a,
           "append": a | b}[kind]
    img = np.ones(xs.shape + (4,))
    img[..., :3] = matplotlib.colors.to_rgb(TEAL)
    img[..., 3] = np.where(sel, 0.55, 0)
    ax.imshow(img, extent=(cx1 - r, cx2 + r, cy - r, cy + r), origin="lower", zorder=1, aspect="auto")
    ax.set_xlim(0, W)
    for x in (cx1, cx2):
        ax.add_patch(Circle((x, cy), r, fc="none", ec=NAVY, lw=2, zorder=2))
    ax.text(cx1 - 0.45, cy + r + 0.08, left, ha="center", va="bottom", fontsize=10.5, fontweight="bold", color=NAVY)
    ax.text(cx2 + 0.45, cy + r + 0.08, right, ha="center", va="bottom", fontsize=10.5, fontweight="bold", color=NAVY)
    ax.set_ylim(0, h + (0.42 if title else 0) + (0.25 if sub else 0) + 0.15)
    names = {"inner": "Inner: only rows that match in BOTH", "left": "Left outer: ALL rows of the left table, matches added",
             "right": "Right outer: ALL rows of the right table", "full": "Full outer: every row from both tables",
             "leftanti": "Left anti: left rows with NO match", "rightanti": "Right anti: right rows with NO match",
             "append": "Append: rows of both stacked (no matching)"}
    ax.text(5.0, cy + 0.1, _wrap(names[kind], 3.9, 11.5), fontsize=11.5, fontweight="bold", color=TEAL, va="bottom")
    if note:
        ax.text(5.0, cy - 0.05, _wrap(note, 3.8, 9.5), fontsize=9.5, color="#222222", va="top")
    return fig


def _draw_sheet(ax, x, ytop, rows, hl, cw=None, rh=0.27, fs=9):
    ncol = max(len(r) for r in rows)
    cw = cw or [1.0] * ncol
    for i, row in enumerate(rows):
        xx = x
        for j in range(ncol):
            v = row[j] if j < len(row) and row[j] is not None else ""
            fc = NAVY if i == 0 else hl.get((i, j), "white")
            ax.add_patch(Rectangle((xx, ytop - (i + 1) * rh), cw[j], rh, fc=fc, ec="#BBBBBB", lw=0.8))
            ax.text(xx + 0.06, ytop - (i + 0.5) * rh, str(v), va="center", fontsize=fs,
                    color="white" if i == 0 else "#1A1A1A", fontweight="bold" if i == 0 else "normal",
                    family="DejaVu Sans Mono" if i and str(v).startswith(" ") else "DejaVu Sans")
            xx += cw[j]
    return sum(cw), len(rows) * rh


def _colw(rows, total=None):
    ncol = max(len(r) for r in rows)
    w = [max(len(str(r[j])) if j < len(r) else 0 for r in rows) * 0.085 + 0.2 for j in range(ncol)]
    if total:
        s = sum(w)
        w = [x * total / s for x in w] if s > total else w
    return w


def _hl(spec, color=LRED):
    if isinstance(spec, dict):
        return spec
    return {tuple(k): color for k in (spec or [])}


def _sheet(rows, hl=None, title=None, sub=None, note=None, good=None):
    cw = _colw(rows, 6.0)
    h = len(rows) * 0.27 + 0.3
    fig, ax = _canvas(h, title, sub)
    hl2 = _hl(hl)
    hl2.update(_hl(good, LGREEN))
    tw, _ = _draw_sheet(ax, 0.15, h - 0.12, rows, hl2, cw)
    if note:
        ax.text(0.15 + tw + 0.3, h - 0.2, _wrap(note, W - tw - 0.6, 10), va="top", fontsize=10, color="#222222", linespacing=1.3)
    return fig


def _before_after(before, after, hl_before=None, hl_after=None, title=None, sub=None, labels=("Before", "After"), mid=None):
    half = (W - 0.3 - 0.9) / 2
    c1, c2 = _colw(before, half), _colw(after, half)
    n = max(len(before), len(after))
    h = n * 0.27 + 0.6
    fig, ax = _canvas(h, title, sub)
    ax.text(0.15, h - 0.12, labels[0], fontsize=10.5, fontweight="bold", color=RED, va="top")
    x2 = 0.15 + sum(c1) + 1.3
    ax.text(x2, h - 0.12, labels[1], fontsize=10.5, fontweight="bold", color=GREEN, va="top")
    _draw_sheet(ax, 0.15, h - 0.4, before, _hl(hl_before, LRED), c1)
    _draw_sheet(ax, x2, h - 0.4, after, _hl(hl_after, LGREEN), c2)
    y = h - 0.4 - n * 0.27 / 2
    _arrow(ax, 0.15 + sum(c1) + 0.15, y, x2 - 0.15, y, color=TEAL, lw=2.5)
    if mid:
        ax.text(0.15 + sum(c1) + 0.65, y + 0.12, _wrap(mid, 1.2, 8.5), ha="center", va="bottom", fontsize=8.5, color=TEAL)
    return fig


def _schema(tables, links, title=None, sub=None, star=False, note=None):
    n = len(tables)
    tw = 1.75
    rh = 0.22
    hmax = max(len(t[1]) for t in tables) * rh + 0.32
    pos = {}
    if star and n > 1:
        h = 2 * hmax + 0.9 if n > 3 else hmax + 0.6
        cx = W / 2 - tw / 2
        pos[tables[0][0]] = (cx, h / 2 + (len(tables[0][1]) * rh + 0.32) / 2) if n > 3 else (cx, h - 0.15)
        others = tables[1:]
        slots = [(0.3, h - 0.15), (W - tw - 0.3, h - 0.15), (0.3, hmax + 0.25), (W - tw - 0.3, hmax + 0.25),
                 (cx - 2.4, h - 0.15), (cx + 2.4, h - 0.15)] if n > 3 else [(0.6, h - 0.15), (W - tw - 0.6, h - 0.15)]
        for t, s in zip(others, slots):
            pos[t[0]] = s
    else:
        h = hmax + 0.4
        gap = (W - 0.3 - n * tw) / max(n - 1, 1)
        for i, t in enumerate(tables):
            pos[t[0]] = (0.15 + i * (tw + gap), h - 0.15)
    fig, ax = _canvas(h, title, sub)
    geo = {}
    for name, cols in tables:
        x, yt = pos[name]
        bh = len(cols) * rh + 0.32
        _box(ax, x, yt - bh, tw, bh, fc="white", ec=NAVY, lw=1.6, r=0.05)
        ax.add_patch(Rectangle((x, yt - 0.3), tw, 0.3, fc=NAVY, ec=NAVY))
        ax.text(x + tw / 2, yt - 0.15, name, ha="center", va="center", color="white", fontweight="bold", fontsize=10)
        for j, c in enumerate(cols):
            key = c.endswith("*")
            c = c.rstrip("*")
            ax.text(x + 0.1, yt - 0.3 - (j + 0.55) * rh, ("🔑 " if False else "") + c, va="center", fontsize=9,
                    color=GOLD if key else "#1A1A1A", fontweight="bold" if key else "normal")
        geo[name] = (x, yt - bh, tw, bh)
    for a, b, *lab in links:
        xa, ya, wa, ha = geo[a]
        xb, yb, wb, hb = geo[b]
        fa = 0.5 + (0.25 if yb + hb / 2 > ya + ha / 2 + 0.1 else -0.25 if yb + hb / 2 < ya + ha / 2 - 0.1 else 0)
        fb = 0.5 + (0.25 if ya + ha / 2 > yb + hb / 2 + 0.1 else -0.25 if ya + ha / 2 < yb + hb / 2 - 0.1 else 0)
        pa = (xa + wa, ya + ha * fa) if xa < xb else (xa, ya + ha * fa)
        pb = (xb, yb + hb * fb) if xa < xb else (xb + wb, yb + hb * fb)
        if abs(xa - xb) < 0.1:
            pa, pb = (xa + wa / 2, ya), (xb + wb / 2, yb + hb)
        ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color=TEAL, lw=1.8)
        if lab:
            l1, l2 = (lab[0].split(":") + [""])[:2] if len(lab) == 1 else lab[:2]
            ax.text(pa[0] + (pb[0] - pa[0]) * 0.12, pa[1] + (pb[1] - pa[1]) * 0.12 + 0.08, l1, fontsize=10, fontweight="bold", color=RED, ha="center")
            ax.text(pa[0] + (pb[0] - pa[0]) * 0.88, pa[1] + (pb[1] - pa[1]) * 0.88 + 0.08, l2, fontsize=10, fontweight="bold", color=RED, ha="center")
    if note:
        ax.text(W / 2, 0.08, note, ha="center", va="bottom", fontsize=9.5, style="italic", color=GREYT)
    return fig


def _cards(items, title=None, sub=None, icons=None, colors=None, cols=None):
    n = len(items)
    cols = cols or n
    nrows = math.ceil(n / cols)
    gap = 0.22
    cw = (W - 0.3 - gap * (cols - 1)) / cols
    bodies = [_wrap(_split(i)[1], cw - 0.2, 9.5) for i in items]
    heads = [_split(i)[0] for i in items]
    hh = max(0.22 + 0.17 * (_lines(_wrap(hd, cw - 0.15, 10.5)) - 1) for hd in heads)
    ch = hh + 0.2 + 0.165 * max(_lines(b) for b in bodies) + (0.42 if icons else 0)
    h = nrows * (ch + 0.2) + 0.05
    fig, ax = _canvas(h, title, sub)
    for i, (hd, bd) in enumerate(zip(heads, bodies)):
        rr, cc = divmod(i, cols)
        x = 0.15 + cc * (cw + gap)
        y = h - 0.1 - (rr + 1) * (ch + 0.2) + 0.2
        c = (colors or SERIES)[i % len(colors or SERIES)]
        _headbody(ax, x, y, cw, ch, hd, "", "white", c)
        top = y + ch - hh - 0.1
        if icons:
            ax.text(x + cw / 2, top - 0.17, icons[i], ha="center", va="center", fontsize=19, color=c, fontweight="bold")
            top -= 0.42
        ax.text(x + 0.1, top, bd, va="top", fontsize=9.5, color="#1A1A1A", linespacing=1.25)
    return fig


def _tree(root, children, title=None, sub=None):
    n = len(children)
    gap = 0.2
    cw = (W - 0.3 - gap * (n - 1)) / n
    bodies = [_wrap(_split(c)[1], cw - 0.2, 9.5) for c in children]
    ch = 0.32 + 0.165 * max((_lines(b) if b else 0) for b in bodies) + 0.1
    h = 0.5 + 0.45 + ch + 0.2
    fig, ax = _canvas(h, title, sub)
    rw = 3.0
    _box(ax, W / 2 - rw / 2, h - 0.6, rw, 0.45, fc=NAVY, ec=NAVY)
    ax.text(W / 2, h - 0.375, root, ha="center", va="center", color="white", fontweight="bold", fontsize=11)
    ytop = h - 0.6 - 0.45
    ax.plot([W / 2, W / 2], [h - 0.6, ytop + 0.22], color="#999999", lw=1.5)
    xs = [0.15 + i * (cw + gap) + cw / 2 for i in range(n)]
    ax.plot([xs[0], xs[-1]], [ytop + 0.22] * 2, color="#999999", lw=1.5)
    for i, c in enumerate(children):
        hd, _ = _split(c)
        ax.plot([xs[i], xs[i]], [ytop + 0.22, ytop], color="#999999", lw=1.5)
        col = SERIES[i % len(SERIES)]
        _headbody(ax, xs[i] - cw / 2, ytop - ch, cw, ch, hd, bodies[i], "white", col)
    return fig


def _formula(parts, title=None, sub=None, result=None):
    """parts: [(text, label or None), ...] -> the formula in big monospace with labelled brackets underneath."""
    fs = 17
    chw = fs * 0.602 / 72
    total = sum(len(p[0]) for p in parts) * chw
    if total > W - 0.4:
        fs = max(10, int(fs * (W - 0.4) / total))
        chw = fs * 0.602 / 72
        total = sum(len(p[0]) for p in parts) * chw
    labelled = [p for p in parts if len(p) > 1 and p[1]]
    h = 0.6 + 0.34 * min(len(labelled), 3) + 0.3 + (0.3 if result else 0)
    fig, ax = _canvas(h, title, sub)
    x = 0.2
    y = h - 0.35
    k = 0
    for i, p in enumerate(parts):
        t, lab = p[0], (p[1] if len(p) > 1 else None)
        c = SERIES[k % len(SERIES)] if lab else "#333333"
        w = len(t) * chw
        ax.text(x, y, t, family="DejaVu Sans Mono", fontsize=fs, color=c, va="center", fontweight="bold")
        if lab:
            lvl = k % 3
            yb = y - 0.25
            yl = yb - 0.18 - 0.34 * lvl
            ax.plot([x + 0.02, x + w - 0.02], [yb, yb], color=c, lw=2)
            ax.plot([x + w / 2] * 2, [yb, yl + 0.1], color=c, lw=1)
            ax.text(x + w / 2, yl, _wrap(lab, 2.4, 9.5), ha="center", va="top", fontsize=9.5, color=c)
            k += 1
        x += w
    if result:
        ax.text(0.2, 0.15, "→ " + result, fontsize=10.5, color=NAVY, fontweight="bold", va="bottom")
    return fig


def _matrix(xlab, ylab, cells, title=None, sub=None):
    h = 2.6
    fig, ax = _canvas(h, title, sub)
    x0, y0, s = 1.4, 0.2, 1.1
    cw = 2.4
    cols = [LGREEN, LGOLD, LGOLD, LRED]
    for i, (hd, bd) in enumerate(cells):            # order: top-left, top-right, bottom-left, bottom-right
        r, c = divmod(i, 2)
        x, y = x0 + c * cw, y0 + (1 - r) * s
        ax.add_patch(Rectangle((x, y), cw, s, fc=cols[i], ec="white", lw=3))
        ax.text(x + cw / 2, y + s - 0.15, hd, ha="center", va="top", fontsize=10.5, fontweight="bold", color=NAVY)
        ax.text(x + cw / 2, y + s - 0.42, _wrap(bd, cw - 0.2, 9), ha="center", va="top", fontsize=9)
    ax.text(x0 + cw, y0 - 0.05, xlab, ha="center", va="top", fontsize=10, color=GREYT)
    ax.text(x0 - 0.1, y0 + s, ylab, ha="right", va="center", fontsize=10, color=GREYT, rotation=90)
    return fig


# ---------------------------------------------------------------- statistical pictures (real numbers)
def _normal(mean, sd, title=None, sub=None, shade=None, marks=None, xlabel=None):
    import numpy as np
    fig, ax = _plot_canvas(2.8, title, sub)
    x = np.linspace(mean - 4 * sd, mean + 4 * sd, 400)
    y = np.exp(-0.5 * ((x - mean) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))
    ax.plot(x, y, color=NAVY, lw=2)
    for k, a in ((1, 0.35), (2, 0.18)):
        m = (x >= mean - k * sd) & (x <= mean + k * sd)
        ax.fill_between(x[m], y[m], color=TEAL, alpha=a, lw=0)
    ax.text(mean, y.max() * 0.45, "68% within 1 SD", ha="center", fontsize=9.5, color="white", fontweight="bold")
    ax.text(mean + 2.9 * sd, y.max() * 0.1, "95% within 2 SD", ha="center", fontsize=9, color=TEAL)
    if shade:
        a, b = shade
        m = (x >= a) & (x <= b)
        ax.fill_between(x[m], y[m], color=GOLD, alpha=0.55, lw=0)
    for v, lab in (marks or {}).items():
        ax.axvline(v, color=RED, lw=1.5, ls="--")
        ax.text(v, y.max() * 1.02, lab, ha="center", fontsize=9, color=RED)
    ticks = [mean + k * sd for k in range(-3, 4)]
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t:,.0f}" if abs(t) >= 10 else f"{t:.1f}" for t in ticks])
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.grid(False)
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=9.5)
    return fig


def _hist(values, title=None, sub=None, bins=None, lines=None, xlabel=None, fmt=None, highlight=None):
    import numpy as np
    fig, ax = _plot_canvas(2.8, title, sub)
    v = np.asarray([x for x in values if x is not None], dtype=float)
    cnt, edges, patches = ax.hist(v, bins=bins or 10, color=TEAL, edgecolor="white", lw=1.2)
    if highlight is not None:
        for i in ([highlight] if isinstance(highlight, int) else highlight):
            patches[i].set_facecolor(GOLD)
    for i, c in enumerate(cnt):
        if c:
            ax.text((edges[i] + edges[i + 1]) / 2, c, f"{int(c)}", ha="center", va="bottom", fontsize=8.5, color="#333333")
    stats = {"mean": float(v.mean()), "median": float(np.median(v))}
    for i, (name, lab) in enumerate((lines or {}).items()):
        val = stats.get(name, name) if isinstance(name, str) else name
        col = [RED, NAVY, GOLD][i % 3]
        ax.axvline(val, color=col, lw=2, ls="--")
        ax.text(val, max(cnt) * (1.08 - 0.13 * i), " " + lab.format(v=val), color=col, fontsize=9.5, fontweight="bold",
                ha="left")
    ax.set_ylim(0, max(cnt) * 1.2)
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=9.5)
    if fmt == "m":
        ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, p: f"₦{x / 1e6:.0f}m"))
    return fig


def _boxplot(values, title=None, sub=None, xlabel=None, fmt=None, annotate=True):
    import numpy as np
    fig, ax = _plot_canvas(2.5, title, sub)
    groups = values if isinstance(values, dict) else {"": values}
    data = [np.asarray(v, dtype=float) for v in groups.values()]
    bp = ax.boxplot(data, vert=False, widths=0.5, patch_artist=True, whis=1.5,
                    medianprops=dict(color=GOLD, lw=2.5), flierprops=dict(marker="o", mfc=RED, mec=RED, ms=6))
    for b in bp["boxes"]:
        b.set(facecolor=LTEAL, edgecolor=TEAL, lw=1.5)
    ax.set_yticks(range(1, len(data) + 1))
    ax.set_yticklabels(list(groups.keys()))
    ax.grid(axis="x", color="#E6E6E6")
    ax.grid(axis="y", visible=False)
    if annotate and len(data) == 1:
        d = data[0]
        q1, med, q3 = np.percentile(d, [25, 50, 75])
        f = (lambda x: f"₦{x:,.0f}") if fmt == "naira" else (lambda x: f"{x:,.1f}".rstrip("0").rstrip("."))
        for val, lab, dy in ((q1, "Q1", 0.36), (med, "Median", -0.4), (q3, "Q3", 0.36)):
            ax.text(val, 1 + dy, f"{lab}\n{f(val)}", ha="center", va="center", fontsize=8.5, color=NAVY)
        fence = q3 + 1.5 * (q3 - q1)
        ax.axvline(fence, color=RED, ls=":", lw=1.3)
        ax.text(fence, 1.42, f" fence {f(fence)}", color=RED, fontsize=8.5, ha="left")
        ax.set_ylim(0.45, 1.6)
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=9.5)
    if fmt == "m":
        ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, p: f"₦{x / 1e6:.0f}m"))
    return fig


def _scatter(x, y, title=None, sub=None, fit=True, xlabel=None, ylabel=None, mark=None, note=None):
    import numpy as np
    fig, ax = _plot_canvas(2.9, title, sub)
    x, y = np.asarray(x, float), np.asarray(y, float)
    ax.scatter(x, y, s=34, color=TEAL, alpha=0.85, edgecolor="white", lw=0.6, zorder=3)
    if mark is not None:
        for i in ([mark] if isinstance(mark, int) else mark):
            ax.scatter([x[i]], [y[i]], s=90, color=RED, zorder=4)
    if fit:
        keep = np.ones(len(x), bool)
        b, a = np.polyfit(x[keep], y[keep], 1)
        xx = np.linspace(x.min(), x.max(), 10)
        ax.plot(xx, a + b * xx, color=GOLD, lw=2.2, zorder=2)
        r = np.corrcoef(x, y)[0, 1]
        ax.text(0.02, 0.92, f"r = {r:.2f}", transform=ax.transAxes, fontsize=11, fontweight="bold", color=NAVY)
    if note:
        ax.text(0.98, 0.06, note, transform=ax.transAxes, ha="right", fontsize=9.5, color=GREYT, style="italic")
    ax.set_xlabel(xlabel or "", fontsize=9.5)
    ax.set_ylabel(ylabel or "", fontsize=9.5)
    return fig


def _line(xs, series, title=None, sub=None, marks=None, ylabel=None, fmt=None, names=None, band=None):
    fig, ax = _plot_canvas(2.8, title, sub)
    if not isinstance(series[0], (list, tuple)):
        series = [series]
    idx = list(range(len(xs)))
    for k, s in enumerate(series):
        ax.plot(idx, s, color=SERIES[k], lw=2.2, marker="o" if len(xs) <= 24 else None, ms=4,
                label=(names[k] if names else None))
    if band:
        lo, hi = band
        ax.fill_between(idx, lo, hi, color=GOLD, alpha=0.25, lw=0)
    step = max(1, len(xs) // 12)
    ax.set_xticks(idx[::step])
    ax.set_xticklabels([str(x) for x in xs][::step], fontsize=8.5)
    for i, lab in (marks or {}).items():
        ax.annotate(lab, (i, series[0][i]), xytext=(0, 14), textcoords="offset points", ha="center", fontsize=9,
                    color=RED, fontweight="bold", arrowprops=dict(arrowstyle="-", color=RED))
    if names:
        ax.legend(fontsize=9, frameon=False, loc="upper left")
    if fmt == "naira":
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, p: f"₦{x:,.0f}"))
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=9.5)
    return fig


def _bars(cats, vals, title=None, sub=None, hl=None, horizontal=False, fmt=None, labels=True, ref=None, colors=None):
    fig, ax = _plot_canvas(max(2.6, 0.28 * len(cats) + 0.9) if horizontal else 2.8, title, sub)
    if horizontal:
        left = min(0.4, (max(len(str(c)) for c in cats) * 0.075 + 0.25) / W)
        pos = ax.get_position()
        ax.set_position([left, pos.y0, 0.96 - left, pos.height])
    hl = [hl] if isinstance(hl, (int, str)) else (hl or [])
    cols = colors or [GOLD if (i in hl or c in hl) else TEAL for i, c in enumerate(cats)]
    f = {"naira": lambda v: f"₦{v:,.0f}", "pct": lambda v: f"{v:.0%}", "m": lambda v: f"₦{v / 1e6:.1f}m",
         "dec1": lambda v: f"{v:,.1f}"}.get(fmt, lambda v: f"{v:,.0f}")
    if horizontal:
        ax.barh(range(len(cats)), vals, color=cols)
        ax.set_yticks(range(len(cats)))
        ax.set_yticklabels(cats, fontsize=9)
        ax.invert_yaxis()
        ax.grid(axis="y", visible=False)
        ax.grid(axis="x", color="#E6E6E6")
        if labels:
            for i, v in enumerate(vals):
                ax.text(v, i, " " + f(v), va="center", fontsize=8.5)
        ax.set_xlim(0, max(vals) * 1.18)
        if fmt:
            ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, p: f(x) if fmt != "naira" else f"₦{x / 1e6:.0f}m"))
    else:
        ax.bar(range(len(cats)), vals, color=cols, width=0.65)
        ax.set_xticks(range(len(cats)))
        ax.set_xticklabels(cats, fontsize=9)
        if labels:
            for i, v in enumerate(vals):
                ax.text(i, v, f(v), ha="center", va="bottom", fontsize=8.5)
        lo = min(0, min(vals))
        ax.set_ylim(lo * 1.15, max(vals) * 1.18)
        if fmt:
            ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, p: f(x) if fmt != "naira" else f"₦{x / 1e6:.1f}m"))
        if lo < 0:
            ax.axhline(0, color="#666666", lw=1)
    if ref is not None:
        val, lab = ref
        (ax.axvline if horizontal else ax.axhline)(val, color=RED, ls="--", lw=1.5)
        if horizontal:
            ax.text(val, -0.6, lab, color=RED, fontsize=9, ha="center")
        else:
            ax.text(len(cats) - 0.5, val, lab, color=RED, fontsize=9, ha="right", va="bottom")
    return fig


def _pie(cats, vals, title=None, sub=None, hole=False):
    fig = plt.figure(figsize=(W, 2.9))
    ax = fig.add_axes([0.02, 0.04, 0.4, 0.8 if title else 0.92])
    if title:
        fig.text(0.15 / W, 1 - 0.12 / 2.9, title, fontsize=13, fontweight="bold", color=NAVY, va="top")
    tot = sum(vals)
    ax.pie(vals, colors=SERIES[:len(vals)], startangle=90, counterclock=False,
           wedgeprops=dict(width=0.42 if hole else 1, edgecolor="white", lw=2))
    if hole:
        ax.text(0, 0, f"₦{tot / 1e6:.1f}m" if tot > 1e5 else f"{tot:,.0f}", ha="center", va="center", fontsize=12,
                fontweight="bold", color=NAVY)
    lx = 0.47
    for i, (c, v) in enumerate(zip(cats, vals)):
        y = 0.75 - i * 0.12
        fig.patches.append(Rectangle((lx, y - 0.03), 0.018, 0.06, transform=fig.transFigure, fc=SERIES[i], ec="none"))
        fig.text(lx + 0.03, y, f"{c}: {v / tot:.0%}", va="center", fontsize=10)
    if sub:
        fig.text(lx, 0.06, _wrap(sub, 4.5, 9.5), fontsize=9.5, color=GREYT, style="italic")
    return fig


def _waterfall(labels, values, title=None, sub=None, fmt="naira"):
    """values: first = start total, then changes (+/-); a final total bar is added."""
    fig, ax = _plot_canvas(2.9, title, sub)
    run = 0
    xs = list(range(len(labels) + 1))
    for i, (lab, v) in enumerate(zip(labels, values)):
        if i == 0:
            ax.bar(i, v, color=NAVY, width=0.6)
            run = v
            ax.text(i, v, f"₦{v / 1e6:.2f}m", ha="center", va="bottom", fontsize=8.5)
            continue
        bottom = run if v >= 0 else run + v
        ax.bar(i, abs(v), bottom=bottom, color=GREEN if v >= 0 else RED, width=0.6)
        ax.plot([i - 1 + 0.3, i - 0.3], [run, run], color="#999999", lw=1)
        run += v
        ax.text(i, bottom + abs(v), f"{'+' if v >= 0 else '−'}₦{abs(v) / 1e6:.2f}m", ha="center", va="bottom", fontsize=8.5)
    ax.bar(len(labels), run, color=GOLD, width=0.6)
    ax.text(len(labels), run, f"₦{run / 1e6:.2f}m", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
    ax.set_xticks(xs)
    ax.set_xticklabels(list(labels) + ["End"], fontsize=9)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, p: f"₦{x / 1e6:.0f}m"))
    return fig


def _funnel(labels, values, title=None, sub=None):
    n = len(labels)
    h = 0.42 * n + 0.2
    fig, ax = _canvas(h, title, sub)
    mx = max(values)
    for i, (lab, v) in enumerate(zip(labels, values)):
        w = 5.0 * v / mx
        y = h - 0.1 - (i + 1) * 0.42
        ax.add_patch(Rectangle((3.6 - w / 2, y + 0.03), max(w, 0.05), 0.36, fc=SERIES[i % len(SERIES)], ec="none"))
        ax.text(0.15, y + 0.21, lab, va="center", fontsize=10, fontweight="bold", color=NAVY)
        pct = f"  ({v / values[0]:.1%} of first)" if i else ""
        ax.text(6.25, y + 0.21, f"{v:,.0f}{pct}", va="center", fontsize=10)
    return fig


def _treemap(groups, title=None, sub=None):
    """groups: {group: {item: value}} -> slice-and-dice treemap."""
    h = 2.8
    fig, ax = _canvas(h, title, sub)
    tot = sum(sum(g.values()) for g in groups.values())
    x = 0.15
    ww = W - 0.3
    for gi, (g, items) in enumerate(sorted(groups.items(), key=lambda kv: -sum(kv[1].values()))):
        gw = ww * sum(items.values()) / tot
        y = 0.1
        gt = sum(items.values())
        for it, v in sorted(items.items(), key=lambda kv: -kv[1]):
            ih = (h - 0.2) * v / gt
            ax.add_patch(Rectangle((x, y), gw, ih, fc=SERIES[gi % len(SERIES)], ec="white", lw=2, alpha=0.9))
            if gw > 0.55 and ih > 0.28:
                ax.text(x + 0.05, y + ih - 0.05, f"{it}\n₦{v / 1e6:.1f}m", va="top", fontsize=8.5, color="white")
            y += ih
        if gw > 0.4:
            ax.text(x + gw / 2, h - 0.05, g, ha="center", va="bottom", fontsize=9, fontweight="bold", color=NAVY)
        x += gw
    ax.set_ylim(0, h + 0.62 if title else h + 0.25)
    return fig


def _sparks(rows, title=None, sub=None, header=("Item", "Trend")):
    """rows: [(label, [values...])] -> a little table with a sparkline per row."""
    n = len(rows)
    h = 0.3 * (n + 1) + 0.25
    fig, ax = _canvas(h, title, sub)
    y = h - 0.1
    ax.add_patch(Rectangle((0.15, y - 0.3), 4.6, 0.3, fc=NAVY))
    ax.text(0.25, y - 0.15, header[0], color="white", va="center", fontweight="bold", fontsize=9.5)
    ax.text(2.0, y - 0.15, header[1], color="white", va="center", fontweight="bold", fontsize=9.5)
    for i, (lab, vals) in enumerate(rows):
        yt = y - 0.3 * (i + 2)
        ax.add_patch(Rectangle((0.15, yt), 4.6, 0.3, fc="white", ec="#DDDDDD"))
        ax.text(0.25, yt + 0.15, lab, va="center", fontsize=9.5)
        lo, hi = min(vals), max(vals)
        xs = [2.0 + 2.5 * k / (len(vals) - 1) for k in range(len(vals))]
        ys = [yt + 0.05 + 0.2 * ((v - lo) / (hi - lo) if hi > lo else 0.5) for v in vals]
        up = vals[-1] > vals[0]
        ax.plot(xs, ys, color=GREEN if up else RED, lw=1.6)
        ax.plot([xs[-1]], [ys[-1]], "o", color=GREEN if up else RED, ms=3.5)
    return fig


DRAW = {k: globals()["_" + ("boxplot" if k == "box" else k)] for k in KINDS}
