"""Week 4 PRACTICAL blocks and the real files they use (00_Tutor_Practicals/Week4_Data)."""
import os

import datakit as K
import w3a as A3
import w4b as B
from pdata import HOSP

_bench = [r for r in B.BENCH[1:]]
_avg = sum(r[1] for r in _bench) / len(_bench)

P4 = {
    "4.11.5": dict(steps=[("Check one store with SUMIFS in Excel (Week 3, 3.3.9 table)",
                           f"{B._sq[1][0]}: ₦{B._sq[1][1]:,} in both")],
                   practical=dict(sheet=False, file="shop.db", steps=[
        ("DB Browser > Open Database > Week4_Data\\shop.db (a copy: the Week 3 file stays untouched)", "The 4 SuperMart tables"),
        ("Execute SQL > paste the AI's SQL below > Execute (F5)", f"{len(B._sq) - 1} rows, one per store with March orders"),
        ("Close Database without writing changes", "The copy is unchanged for the next class"),
    ])),
    "4.14.2": dict(about="The benchmark table inside Week4_Data\\benchmark_alos_2024.pdf, with the PDF's own average row.",
                   practical=dict(file="benchmark_alos_2024.pdf", steps=[
        ("Open benchmark_alos_2024.pdf; read the notes under the table",
         "Period: Jan-Dec 2024. Population: all inpatients including maternity. These matter in 4.14.1 and 4.14.3"),
        ("Data > Get Data > From File > From PDF > benchmark_alos_2024.pdf > Table001 > Load ▾ > Load To… > Existing "
         "worksheet =$A$1", f"{len(_bench)} ward types and the PDF's average row ({_avg:.2f})"),
        ("Below the table type =AVERAGE( over the four benchmark values )", f"{_avg:.2f}: the same as the PDF, so nothing was lost in extraction"),
    ])),
}


def write(folder):
    j = lambda *p: os.path.join(folder, *p)  # noqa: E731
    K.write_sqlite(j("shop.db"), "\n".join(A3.SETUP))
    K.write_pdf(j("benchmark_alos_2024.pdf"), "Average Length of Stay by Ward Type, 2024",
                "Annual benchmark for general hospitals with 30 to 60 beds. ALOS = total inpatient days ÷ discharges.",
                ["Ward type", "Benchmark ALOS (days)", "Hospitals reporting"],
                [[r[0], f"{r[1]:.1f}", str(n)] for r, n in zip(_bench, [41, 39, 44, 36])],
                footer_rows=[["Average of ward types", f"{_avg:.2f}", ""]],
                notes=["Period: 1 January to 31 December 2024 (full year).",
                       "Population: all inpatients, including maternity and day-case admissions.",
                       "Source: Hospital Performance Network survey (fictional data for the ETEH Bootcamp)."],
                org="HOSPITAL PERFORMANCE NETWORK", widths=[150, 140, 120])
