"""Writers for the real files in 00_Tutor_Practicals/Week<N>_Data (CSV/TXT, XLSX, XLS, PDF, HTML, SQLite).

Every writer is deterministic (fixed document dates), so rebuilding does not change files that did not change."""
import datetime as dt
import os

import pandas as pd
import xlsxwriter

from pdata import _py, csv_lines

FIXED = dt.datetime(2025, 7, 1, 9, 0, 0)


def lines_of(df, sep=",", **kw):
    """The exact text lines the practicals show for a DataFrame (same rules as pdata.csv_lines)."""
    return [r[0] for r in csv_lines(df, sep=sep, **kw)["rows"][1:]]


def write_lines(path, lines, bom=False, encoding="utf-8"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = "\r\n".join(lines) + "\r\n"
    with open(path, "wb") as fh:
        fh.write((b"\xef\xbb\xbf" if bom else b"") + data.encode(encoding))


def write_csv(path, df, sep=",", **kw):
    write_lines(path, lines_of(df, sep=sep, **kw))


NUM = {"naira": "₦#,##0", "int": "#,##0", "pct": "0%", "dec1": "0.0", "date": "yyyy-mm-dd", "dt": "yyyy-mm-dd hh:mm"}


def write_xlsx(path, sheets):
    """sheets: list of dict(name, df, table=None, fmts={col: key}, formulas={col: '=...'}, title=None)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    wb = xlsxwriter.Workbook(path, {"strings_to_numbers": False})
    wb.set_properties({"created": FIXED, "author": "ETEH Bootcamp", "title": os.path.basename(path)})
    for sh in sheets:
        ws = wb.add_worksheet(sh["name"])
        df = sh["df"]
        fm = {c: wb.add_format({"num_format": NUM[k]}) for c, k in (sh.get("fmts") or {}).items()}
        datef = wb.add_format({"num_format": "yyyy-mm-dd"})
        r0 = 0
        if sh.get("title"):
            ws.write(0, 0, sh["title"], wb.add_format({"bold": True, "font_size": 13}))
            r0 = 2
        for j, c in enumerate(df.columns):
            ws.set_column(j, j, max(11, min(30, len(str(c)) + 4, max(len(str(v)) for v in df[c]) + 3)), fm.get(c))
        rows = []
        for rec in df.itertuples(index=False):
            out = []
            for c, v in zip(df.columns, rec):
                v = _py(v)
                if isinstance(v, dt.date) and not isinstance(v, dt.datetime):
                    v = v.strftime("%Y-%m-%d")
                if isinstance(v, str) and len(v) == 10 and v[4] == "-" and v[7] == "-" and c not in (sh.get("text") or ()):
                    v = dt.datetime.strptime(v, "%Y-%m-%d")
                out.append(v)
            rows.append(out)
        cols = [{"header": str(c)} for c in df.columns]
        for c, f in (sh.get("formulas") or {}).items():
            cols[list(df.columns).index(c)]["formula"] = f
        for i, rec in enumerate(rows):
            for j, v in enumerate(rec):
                c = df.columns[j]
                if c in (sh.get("formulas") or {}):
                    continue
                if isinstance(v, dt.datetime):
                    ws.write_datetime(r0 + 1 + i, j, v, fm.get(c, datef))
                elif v is None:
                    ws.write_blank(r0 + 1 + i, j, None)
                else:
                    ws.write(r0 + 1 + i, j, v, fm.get(c))
        if sh.get("table", True):
            ws.add_table(r0, 0, r0 + len(rows), len(df.columns) - 1,
                         {"name": sh.get("table") or None, "columns": cols, "style": "Table Style Medium 2"})
        else:
            hdr = wb.add_format({"bold": True, "bottom": 1})
            for j, c in enumerate(df.columns):
                ws.write(r0, j, c, hdr)
        for extra in sh.get("cells") or []:            # (row, col, value, fmt-dict)
            ws.write(extra[0], extra[1], extra[2], wb.add_format(extra[3]) if len(extra) > 3 else None)
    wb.close()


def write_xls(path, sheets):
    """Old Excel 97-2003 .xls (values only, plus optional simple formulas per column)."""
    import xlwt
    os.makedirs(os.path.dirname(path), exist_ok=True)
    wb = xlwt.Workbook(encoding="utf-8")
    bold = xlwt.easyxf("font: bold on")
    datef = xlwt.easyxf(num_format_str="yyyy-mm-dd")
    for sh in sheets:
        ws = wb.add_sheet(sh["name"])
        df = sh["df"]
        for j, c in enumerate(df.columns):
            ws.write(0, j, str(c), bold)
            ws.col(j).width = 256 * max(11, len(str(c)) + 3)
        for i, rec in enumerate(df.itertuples(index=False), 1):
            for j, v in enumerate(rec):
                c = df.columns[j]
                if c in (sh.get("formulas") or {}):
                    ws.write(i, j, xlwt.Formula(sh["formulas"][c].format(r=i + 1)))
                    continue
                v = _py(v)
                if isinstance(v, dt.date) and not isinstance(v, dt.datetime):
                    v = v.strftime("%Y-%m-%d")
                if isinstance(v, str) and len(v) == 10 and v[4] == "-" and v[7] == "-":
                    ws.write(i, j, dt.datetime.strptime(v, "%Y-%m-%d"), datef)
                elif v is not None:
                    ws.write(i, j, v)
    wb.save(path)


def _font():
    import matplotlib
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    base = os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf")
    if "DejaVu" not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont("DejaVu", os.path.join(base, "DejaVuSans.ttf")))
        pdfmetrics.registerFont(TTFont("DejaVu-Bold", os.path.join(base, "DejaVuSans-Bold.ttf")))
    return "DejaVu", "DejaVu-Bold"


def write_pdf(path, title, subtitle, header, rows, notes=(), footer_rows=(), widths=None, org=None, landscape=False):
    """A one-table PDF laid out like a real bulletin or statement (ruled grid, so Excel's From PDF finds the table)."""
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.pagesizes import landscape as land
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
    reg, bold = _font()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    doc = SimpleDocTemplate(path, pagesize=land(A4) if landscape else A4, title=title, author=org or "ETEH Bootcamp",
                            leftMargin=40, rightMargin=40, topMargin=40, bottomMargin=40, invariant=1)
    st_org = ParagraphStyle("o", fontName=bold, fontSize=9, textColor=colors.HexColor("#0E6E6E"))
    st_t = ParagraphStyle("t", fontName=bold, fontSize=15, leading=19, textColor=colors.HexColor("#1F3A5F"))
    st_s = ParagraphStyle("s", fontName=reg, fontSize=9.5, leading=13, textColor=colors.HexColor("#444444"))
    st_n = ParagraphStyle("n", fontName=reg, fontSize=8, leading=11, textColor=colors.HexColor("#555555"))
    story = []
    if org:
        story += [Paragraph(org, st_org), Spacer(1, 4)]
    story += [Paragraph(title, st_t), Spacer(1, 3), Paragraph(subtitle, st_s), Spacer(1, 12)]
    data = [header] + [list(r) for r in rows] + [list(r) for r in footer_rows]
    tb = Table(data, colWidths=widths, repeatRows=1)
    style = [("FONT", (0, 0), (-1, -1), reg, 9), ("FONT", (0, 0), (-1, 0), bold, 9),
             ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F3A5F")), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
             ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#888888")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
             ("ROWBACKGROUNDS", (0, 1), (-1, len(rows)), [colors.white, colors.HexColor("#F2F5F8")])]
    for j, v in enumerate(rows[0] if rows else []):
        if isinstance(v, str) and v[:1].isdigit() and v.replace(",", "").replace(".", "").isdigit():
            style.append(("ALIGN", (j, 1), (j, -1), "RIGHT"))
    if footer_rows:
        style.append(("FONT", (0, len(rows) + 1), (-1, -1), bold, 9))
    tb.setStyle(TableStyle(style))
    story += [tb, Spacer(1, 12)]
    for n in notes:
        story += [Paragraph(n, st_n), Spacer(1, 2)]
    doc.build(story)


def write_sqlite(path, script):
    import sqlite3
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path):
        os.remove(path)
    con = sqlite3.connect(path)
    con.executescript(script)
    con.commit()
    con.execute("VACUUM")
    con.close()


def money(v):
    return f"{int(v):,}"


def frame(rows):
    return pd.DataFrame(rows[1:], columns=rows[0])
