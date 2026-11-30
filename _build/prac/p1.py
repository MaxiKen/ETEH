"""Week 1 PRACTICAL blocks and the real files they use (00_Tutor_Practicals/Week1_Data)."""
import os

import pandas as pd

import datakit as K
from pdata import RETAIL, STAFF

# ---------------------------------------------------------------- 1.3.3 the system export of the typed staff list
STAFF15 = STAFF.head(15)[["StaffID", "Name", "Dept", "Grade", "Location", "MonthlySalary", "Rating"]]
_top = STAFF15.loc[STAFF15.MonthlySalary.idxmax()]

# ---------------------------------------------------------------- 1.3.4 a folder of monthly POS exports
_r = RETAIL.copy()
_r["Mon"] = pd.to_datetime(_r.OrderDate).dt.month
MONTHS = {m: _r[_r.Mon == m][["OrderID", "OrderDate", "Store", "Category", "Qty", "Sales"]] for m in (1, 2, 3, 4)}
_nq1 = sum(len(MONTHS[m]) for m in (1, 2, 3))
N_APR = len(MONTHS[4])

# ---------------------------------------------------------------- 1.5.4 one table saved in three formats
Q1 = _r[_r.Mon <= 3][["OrderID", "OrderDate", "Store", "Product", "Qty", "UnitPrice"]].reset_index(drop=True)
Q1["Value"] = Q1.Qty * Q1.UnitPrice
_stores = sorted(Q1.Store.unique())

# ---------------------------------------------------------------- 1.9.1 an untidy branch report
_zone = RETAIL.groupby("Store").Zone.first()
_city = RETAIL.groupby("Store").City.first()
PIV = _r[_r.Mon <= 3].pivot_table(index="Store", columns="Mon", values="Sales", aggfunc="sum", fill_value=0)

P1 = {
    "1.3.3": dict(practical=dict(file="staff_hr_export.csv", steps=[
        ("On the new sheet: Data > From Text/CSV > staff_hr_export.csv > Load ▾ > Load To… > Existing worksheet =$A$1 > OK",
         "The same 15 staff, exactly as the HR system exported them: 7 columns, no retyping"),
        ("Sort MonthlySalary largest to smallest; look at the Rating column",
         f"Top salary {K.money(_top.MonthlySalary)} ({_top.Name}), not the typed {K.money(_top.MonthlySalary * 10)}; no rating above "
         f"{STAFF15.Rating.max()}. The file has none of the typing errors tinted red below"),
    ])),
    "1.3.4": dict(practical=dict(file="sales_by_month (folder of 3 CSV files)", steps=[
        ("Open the folder Week1_Data\\sales_by_month in File Explorer",
         "Three POS exports, one per month: 2025-01_sales.csv, 2025-02_sales.csv, 2025-03_sales.csv, same columns"),
        ("Data > Get Data > From File > From Folder > select sales_by_month > Open",
         "A window lists the three files with their dates and sizes: Excel is reading the folder, not one file"),
        ("Combine ▾ > Combine & Load To… > Table > Existing worksheet =$A$1 > OK (accept the sample file)",
         f"One table of {_nq1} orders from all three months, with a Source.Name column saying which file each row came from"),
        ("Point at Data > Get Data > From Database",
         "Databases (SQL Server, Access, ODBC) are connected the same way: Week 3"),
    ])),
    "1.5.4": dict(steps=None, practical=dict(sheet=False, file=["formats\\supermart_q1.xlsx", "formats\\supermart_q1.csv",
                                                                 "formats\\supermart_q1.xls"], steps=[
        ("File > Open > Week1_Data\\formats\\supermart_q1.xlsx; click any Value cell",
         "Two sheets (Orders, Summary). The formula bar shows =[@Qty]*[@UnitPrice]; ₦ formats and table colours are kept"),
        ("File > Open > supermart_q1.csv (same folder)",
         "One sheet only: the Summary sheet is gone. Value is a plain number with no formula, no table, no ₦ format"),
        ("File > Open > supermart_q1.xls",
         "The title bar says Compatibility Mode: the 2003 format (65,536 rows at most, no tables)"),
        ("Go back to the .xlsx > F12 > Save as type: CSV UTF-8 > Save",
         "Excel warns that only the active sheet is saved and features may be lost. Click Cancel: this is why you never "
         "keep working files as CSV"),
        ("Close the three files without saving", "The originals stay as they are for the next class"),
    ])),
    "1.9.1": dict(practical=dict(sheet=False, file="branch_report_untidy.xlsx", steps=[
        ("File > Open > Week1_Data\\branch_report_untidy.xlsx",
         "A real-looking quarterly report: title rows, merged headings, zone headings, subtotals. Neat on paper"),
        ("Click any sales figure > Data > Sort Smallest to Largest",
         "Excel refuses: 'To do this, all the merged cells need to be the same size.'"),
        ("Click any sales figure > Insert > PivotTable > OK",
         "Excel refuses: 'The PivotTable field name is not valid.' The header row has merged and empty cells"),
        ("Point at each problem and name its law",
         "Title and two header rows (Law 4), merged cells (Law 11), zone and subtotal rows inside the data (Laws 1, 8), a "
         "blank spacer row (Law 5), 'Ikeja, Lagos' in one cell (Law 3), months across columns (Law 2), audit dates typed "
         "three ways (Law 6), 'N/A' and blanks (Law 7), the zone written four ways (Law 9), a typed total that is wrong "
         "(Law 10), no note saying what the figures are (Law 12)"),
        ("Close without saving. Each law topic below fixes one of these problems",
         "Come back to this file at the end of the sheet: every problem now has a name and a fix"),
    ])),
}


def _untidy(path):
    import xlsxwriter
    wb = xlsxwriter.Workbook(path)
    wb.set_properties({"created": K.FIXED, "author": "Sales Office", "title": "Branch report Q1 2025"})
    ws = wb.add_worksheet("Q1 Report")
    F = lambda **k: wb.add_format(k)  # noqa: E731
    title = F(bold=True, font_size=14, font_color="white", bg_color="#1F3A5F", align="center")
    hdr = F(bold=True, bg_color="#D9E1F2", border=1, align="center", valign="vcenter", text_wrap=True)
    zone = F(bold=True, italic=True, bg_color="#FCE4D6", border=1)
    num = F(num_format="#,##0", border=1)
    txt = F(border=1)
    sub = F(bold=True, num_format="#,##0", top=1, bottom=1, bg_color="#F2F2F2")
    ws.set_column("A:A", 14)
    ws.set_column("B:B", 20)
    ws.set_column("C:F", 12)
    ws.set_column("G:G", 13)
    ws.set_column("H:H", 26)
    ws.merge_range("A1:H1", "SUPERMART NIGERIA LTD  -  BRANCH SALES REPORT, Q1 2025", title)
    ws.merge_range("A2:H2", "Prepared by the Sales Office. DRAFT - do not circulate.", F(italic=True))
    ws.merge_range("A4:A5", "Branch", hdr)
    ws.merge_range("B4:B5", "Location", hdr)
    ws.merge_range("C4:E4", "Sales", hdr)
    for j, m in enumerate(["Jan", "Feb", "Mar"]):
        ws.write(4, 2 + j, m, hdr)
    ws.merge_range("F4:F5", "Q1 Total", hdr)
    ws.merge_range("G4:G5", "Last audit", hdr)
    ws.merge_range("H4:H5", "Remarks", hdr)
    groups = [("SOUTH-WEST", ["Ikeja", "Lekki", "Bodija"]), ("North Central", ["Wuse", "Garki"]),
              ("S/South", ["Trans-Amadi"]), ("SE", ["Ogui"]), ("North-West", ["Sabon Gari"])]
    audits = {"Ikeja": "03/04/2025", "Lekki": "April 5", "Bodija": "2025-04-07", "Wuse": "07/04/25", "Garki": "",
              "Trans-Amadi": "8 Apr", "Ogui": "04/09/2025", "Sabon Gari": "10-Apr-2025"}
    remarks = {"Bodija": "Mar low: closed 2 weeks (repairs)", "Garki": "* figures to follow", "Sabon Gari": "new manager"}
    r, grand = 5, 0
    for gi, (gname, stores) in enumerate(groups):
        ws.merge_range(r, 0, r, 7, gname, zone)
        r += 1
        gsum = 0
        for s in stores:
            vals = [int(PIV.loc[s, m]) if s in PIV.index and m in PIV.columns else 0 for m in (1, 2, 3)]
            ws.write(r, 0, s, txt)
            ws.write(r, 1, f"{s}, {_city[s]}", txt)
            for j, v in enumerate(vals):
                if v == 0:
                    ws.write(r, 2 + j, "N/A" if s == "Garki" else "", txt)
                elif s == "Trans-Amadi" and j == 1:
                    ws.write_string(r, 2 + j, f"₦{v:,}", txt)          # a number stored as text
                else:
                    ws.write_number(r, 2 + j, v, num)
            total = sum(vals) + (100000 if s == "Lekki" else 0)        # a typed total that does not add up
            ws.write_number(r, 5, total, num)
            ws.write(r, 6, audits[s], txt)
            ws.write(r, 7, remarks.get(s, ""), txt)
            gsum += sum(vals)
            r += 1
        if gi == 0:
            r += 1                                                         # a blank spacer row inside the data
        ws.write(r, 0, "Subtotal", sub)
        ws.write(r, 1, "", sub)
        ws.write_number(r, 5, gsum, sub)
        grand += gsum
        r += 1
    ws.write(r + 1, 0, "GRAND TOTAL", F(bold=True))
    ws.write_number(r + 1, 5, grand, F(bold=True, num_format="#,##0", top=2))
    wb.close()


def write(folder):
    K.write_csv(os.path.join(folder, "staff_hr_export.csv"), STAFF15)
    for m, d in MONTHS.items():                         # April waits in next_month for the refresh demo (1.3.4)
        K.write_csv(os.path.join(folder, "sales_by_month" if m < 4 else "next_month", f"2025-{m:02d}_sales.csv"), d)
    fmt = os.path.join(folder, "formats")
    summ = pd.DataFrame({"Store": _stores, "Value": [0] * len(_stores)})
    K.write_xlsx(os.path.join(fmt, "supermart_q1.xlsx"), [
        dict(name="Orders", df=Q1, table="tOrders", fmts={"UnitPrice": "naira", "Value": "naira"},
             formulas={"Value": "=[@Qty]*[@UnitPrice]"}),
        dict(name="Summary", df=summ, table="tSummary", fmts={"Value": "naira"},
             formulas={"Value": "=SUMIF(tOrders[Store],[@Store],tOrders[Value])"})])
    K.write_csv(os.path.join(fmt, "supermart_q1.csv"), Q1)
    K.write_xls(os.path.join(fmt, "supermart_q1.xls"), [dict(name="Orders", df=Q1, formulas={"Value": "E{r}*F{r}"})])
    _untidy(os.path.join(folder, "branch_report_untidy.xlsx"))
