"""Excel-safety patches for xlsxwriter, imported by xlhelp and lkit (so by every build script).

1. Number formats: a literal currency sign such as ₦ is wrapped in quotes ("₦"#,##0). Excel's format grammar only
   guarantees a short list of literal characters without quotes; quoting is always valid in every Excel version.
"""
import xlsxwriter.format as _fmt

LITERALS = "₦"


def quote_literals(code):
    if not isinstance(code, str):
        return code
    out, inq, i = [], False, 0
    while i < len(code):
        ch = code[i]
        if ch == '"':
            inq = not inq
        elif ch == "\\" and i + 1 < len(code):
            out.append(code[i:i + 2])
            i += 2
            continue
        elif ch in LITERALS and not inq:
            out.append(f'"{ch}"')
            i += 1
            continue
        out.append(ch)
        i += 1
    return "".join(out)


if not getattr(_fmt.Format, "_eteh_safe", False):
    _orig = _fmt.Format.set_num_format

    def set_num_format(self, num_format=0):
        return _orig(self, quote_literals(num_format))

    _fmt.Format.set_num_format = set_num_format
    _fmt.Format._eteh_safe = True


# 2. Row heights: Excel's maximum is 409 points; a taller row makes Excel 2019 "repair" the file.
# 3. Formulas cached as "" are written as t="str" with an empty value (what Excel itself saves), never an untyped <v></v>.
import xlsxwriter.worksheet as _ws

MAX_ROW_HEIGHT = 409

if not getattr(_ws.Worksheet, "_eteh_safe", False):
    _orig_set_row = _ws.Worksheet.set_row

    def set_row(self, row, height=None, cell_format=None, options=None):
        if height is not None and height > MAX_ROW_HEIGHT:
            height = MAX_ROW_HEIGHT
        return _orig_set_row(self, row, height, cell_format, options)

    _orig_formula_el = _ws.Worksheet._xml_formula_element

    def _xml_formula_element(self, formula, result, attributes):
        if result == "" and not any(a[0] == "t" for a in attributes):
            attributes = list(attributes) + [("t", "str")]
        return _orig_formula_el(self, formula, result, attributes)

    _ws.Worksheet.set_row = set_row
    _ws.Worksheet._xml_formula_element = _xml_formula_element
    _ws.Worksheet._eteh_safe = True
