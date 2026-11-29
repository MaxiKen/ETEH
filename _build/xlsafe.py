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
