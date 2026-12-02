# ETEH Excel Data Analytics Bootcamp: Delivery Pack

Eaglet2EagleHub Ltd · Instructor: Abdulrahaman Kehinde

> **New to the pack? Read `HOW_TO_USE_THIS_PACK.md` first.** It explains which file to open and when.

A complete Excel data analytics bootcamp: four teaching weeks and a capstone week (Week 5). Every week has a slide deck
and a class workbook. Weeks 1-4 also have a graded assignment with an answer key. Week 5 has three worked capstones and
four student projects. Every number on a slide or in a workbook is calculated from the bootcamp datasets.

## Requirements
- **Microsoft Excel 2021 on Windows** (Excel 2024 and Microsoft 365 work too). The workbooks use Excel 2021 functions
  as live formulas: XLOOKUP, FILTER, UNIQUE, SORT, SORTBY and SEQUENCE. Power Query is built in (Data › Get Data).
- Every workbook opens with no "repair" or "can't load some content" message. No PivotTable, slicer or external-link
  parts are stored in the files: the tutor builds every PivotTable live in class.
- Only two functions on the slides are newer than Excel 2021: TEXTBEFORE and TEXTAFTER (Microsoft 365 / Excel 2024).
  The workbook shows their result as a typed value and teaches the LEFT/MID + FIND method that works in Excel 2021.
- Week 3: DB Browser for SQLite (free). The SQLite ODBC driver is optional (module 3.3).

## What is in the pack
| Week | Slide deck | Slides · topics | Modules | Section Examples sheets |
|---|---|---|---|---|
| 1 | `ETEH_Week1_Slides_Foundations.pptx` | 146 · 111 | 1.1-1.9: analytics thinking, the Excel workspace, formulas, Excel tables, tidy data | 9 |
| 2 | `ETEH_Week2_Slides_PowerQuery_PivotTables.pptx` | 220 · 175 | 2.1-2.11: external files, Power Query, cleaning, 61 analytical functions, M, PivotTables and PivotCharts | 12 (2.8A, 2.8B) |
| 3 | `ETEH_Week3_Slides_Databases_Dashboards.pptx` | 168 · 124 | 3.1-3.10: databases and SQL, ODBC, merge and append, the Data Model, chart types, dashboards | 11 (3.6A, 3.6B) |
| 4 | `ETEH_Week4_Slides_Statistics_Forecasting_AI.pptx` | 179 · 118 | 4.1-4.14: statistics, regression, forecasting, what-if, storytelling, auditing, AI and ethics | 15 (with `4.10 Audit Case`) |
| 5 | `ETEH_Week5_Slides_Capstone_Career.pptx` | 118 · 78 | P.1-P.9: the project lifecycle, three capstones, QA, the executive defence, portfolio and interviews | 9 |

```
ETEH_Bootcamp_Pack/
  ETEH_Week1_Slides_Foundations.pptx … ETEH_Week5_Slides_Capstone_Career.pptx
  README.md, HOW_TO_USE_THIS_PACK.md
  00_Tutor_Practicals/ETEH_Week1_Practicals.xlsx … ETEH_Week4_Practicals.xlsx
  01_Section_Examples/Week_1 … Week_5/ETEH_WeekN_Section_Examples.xlsx (+ Module_M.m_Files/)
  02_Assignments/Week_1 … Week_4/ETEH_WeekN_Assignment.xlsx (+ Assignment_Files/ in Weeks 2-3)
  03_Instructor_Projects/Week_1 … Week_4/ETEH_WeekN_Assignment_Answer_Key.xlsx
  03_Instructor_Projects/Week_5/Capstone_1_SuperMart_Stores, Capstone_2_Kingsway_University,
                                Capstone_3_Mercyland_Hospital, Project_Answer_Keys
  04_Student_Projects/Week_5/Project_1_SuperMart_Online_SQL, Project_2_AtlanticPearl_Hotel,
                             Project_3_Mercyland_Diabetes_Screening, Project_4_Talent_Salary_Benchmark
```
`03_Instructor_Projects` is for tutors only. Remove it before sharing the pack with students.

## The slides
- One slide per mini-section, numbered like the workbook (for example `2.3.4`). Each topic shows only the parts it needs:
  a definition, a plain-English explanation, an analogy, a few rows of a named table from the workbook, formulas with
  their results, and a "watch out".
- Every week opens with a title slide, a welcome slide, the roadmap (each module with its topic count and workbook
  sheet) and "How This Week Works" (which workbook to open and how it is marked). Every module opens with its learning
  outcomes and topic list and closes with key takeaways; the speaker notes say which workbook sheet to use.
- The table names on the slides are the table names in that week's workbook (for example `tSalary` and `tStudents` in
  Week 4), so every formula on a slide can be typed into the workbook as shown.

## Tutor Practicals (00): the quick version for class
Four small workbooks, one per teaching week, for when class time is short. They are deliberately simpler than the
Section Examples: **one example per slide topic**, in the same order as the slides (1.1.1 … 4.14.5), so the tutor
can show each idea in a minute or two and move on. They are **tutor-only**: a demo script with no learner questions,
exercises or handout text (learner exercises stay in `01_Section_Examples`). Each topic shows only what it needs, so
talk-only topics stay short.

**INTERACTIVE blocks (purple; Weeks 1-4).** Every Week 1 topic (111), every Week 2 topic
(175), every Week 3 topic (124) and every Week 4 topic (118) has one live block made for that topic: guess then reveal, class votes, drop-down what-ifs,
predict-then-prove grids, races, puzzles such as "crack the filter", or a miswritten cell to correct while two totals
react. Week 2 adds Power Query step simulators (tick a step, watch the preview change), break-it-then-catch-it
checkers, function builders, PivotTable look-alikes (filters, grouping, Show Values As, Top N, slicers) whose numbers
match the real PivotTable, and PivotChart blocks with a live chart that redraws when the tutor changes a field. Week 3 adds
SQL clause builders, Merge/Append join counters, Data Model and Power Pivot look-alikes (relationships, Show Values As,
year to date),
chart linters and live charts for every chart type (waterfall, funnel, histogram bins, box plot, sparklines), dashboard
builders (KPI cards, slicers, timelines, grid and print calculators, a contrast checker) and a reconcile-the-gap clinic. Week 4 adds
statistics simulators (drag an outlier, live histograms and bell curves, a correlation guess game, a live trend line
and forecast), what-if inputs and data tables, a goal-seek check, storytelling and slide linters, a formula-audit
clinic, AI-answer checkers (recalculate, control totals, keep/fix/discard), ethics blocks (singling out, small-count
suppression, a fairness check, retention) and benchmark fitness and decision-memo builders. The tutor changes the **blue** cell (the
**red** one is the miswritten value), the **green** live cells react, and numbered steps say what to do
and what appears, written directly so the workbook can be shown on screen to students; the last step resets the block. `Start_Here` lists every block with a link to it
(INTERACTIVE MENU).

Next to the workbooks, **`Week1_Data` … `Week4_Data`** hold the real files the **PRACTICAL** blocks import. Copy the
whole `00_Tutor_Practicals` folder to the class laptop so the files sit beside the workbooks.

| Folder | Files | Used in |
|---|---|---|
| `Week1_Data` | `staff_hr_export.csv`; `sales_by_month\` (three monthly POS CSVs); `formats\supermart_q1` as .xlsx, .csv and .xls; `branch_report_untidy.xlsx` (merged headings, subtotals, mixed dates …) | 1.3.3, 1.3.4, 1.5.4, 1.9.1 |
| `Week2_Data` | `hotel_bookings.xlsx` + `_2003.xls`, `orders.csv`, `orders.json` (the same orders, nested), `admissions.txt` (pipes), `customers.csv` (quoted commas), `customers_bank.csv` (leading zeros, dd/mm dates), `eu_prices.csv` (; and comma decimals), `naira_prices.csv` (UTF-8 ₦ and Yoruba diacritics), `patients.xlsx`, `momo_week.csv`, `abuja_weather.txt` (tabs), `orders_jan_feb.xlsx` (two sheets), `Agents\` + `Agents_new\` (folder import and refresh), `fuel_prices.csv`, `store_directory.html`, `market_bulletin.pdf`, `bank_statement.pdf`, `supermart_sales_2025.csv` (2,400 orders, a full year), `paged_export.csv` (repeated headers and TOTAL rows) | 2.1.2-2.1.8, 2.2.5, 2.2.10, 2.3.1-2.3.7, 2.4.1-2.4.4, 2.5.14, 2.5.17, 2.10.5 |
| `Week3_Data` | `shop.db` (SQLite), `shop_setup.sql`, `orders.csv`, `visits.csv` | 3.2.2, 3.3.3, 3.3.5, 3.3.6, 3.3.8, 3.10.2, 3.10.3 |
| `Week4_Data` | `benchmark_alos_2024.pdf`, `shop.db` (a copy for the AI-SQL check) | 4.11.5, 4.14.2 |

Every file is built from the same data as the sheet, so what the import shows matches the rows on the topic. The
Start_Here tab of each workbook lists its files and the topics that use them.

| Workbook | Sheets (modules) | Topics | Calculated tasks |
|---|---|---|---|
| `ETEH_Week1_Practicals.xlsx` | 9 (1.1-1.9) | 111 | 140 |
| `ETEH_Week2_Practicals.xlsx` | 12 (2.1-2.11) | 175 | 166 |
| `ETEH_Week3_Practicals.xlsx` | 11 (3.1-3.10) | 124 | 73 |
| `ETEH_Week4_Practicals.xlsx` | 14 (4.1-4.14) | 118 | 100 |

Every topic has a teal band with its number and title, then reads top to bottom as **concept → data → conclusion**,
showing only the parts that topic needs:
- **CONCEPT** first: the term in bold and a one-line explanation (two or three terms where the topic compares them),
  followed by a one- or two-line **note**;
- a green **PRACTICAL** block where the topic is about a real file (importing CSV, TXT, PDF, web pages, folders,
  workbooks, databases). It names the file in the WeekN_Data folder and gives numbered steps in the tutor's routine:
  insert a new sheet, import the file onto it and show it, delete the sheet (and its query), then explain from the
  topic's rows on the week sheet. Steps that change a file (adding a file to a folder, editing a price, inserting an
  order) end by putting it back, so the next class starts clean;
- **THE DATA**, only where the topic needs a table: one line saying what the table is (what each row is, which
  columns matter, and which later topics reuse it). Talk-only topics have no table;
- a **dataset**, only where the topic needs one. The data is realistic and varied, with enough rows and columns to
  look like real work: SuperMart retail orders (80 orders, 14 columns), hospital admissions, university marks, hotel
  bookings, staff records, market prices, courier deliveries, mobile-money transfers, rainfall, farm yields,
  electricity bills, help-desk tickets, loans, rents, petrol prices, government permits and more. A topic can have
  more than one table (for example a lookup list beside the orders).
  - For data cleaning, each problem gets its own small, targeted table with the problem planted in it (extra spaces,
    numbers stored as text, mixed date formats, duplicates, placeholders such as N/A, and so on).
  - For summarising topics (PivotTables, Group By, KPIs), the long **raw data** is shown next to its **summary**, so
    the difference between data and information is visible. A long table is shown once per sheet as a named table and
    later topics point back to it;
- **Do this** rows: the tutor types the formula into the yellow **TYPE HERE** cell, and the grey **Answer** cell shows
  what should appear. Click the **+** in the left margin to open a hidden row holding the finished live formula and
  its text;
- **Do / You should see** steps for mouse work (Power Query, PivotTables, charts, Goal Seek, protection …), with the
  finished result grid hidden under the same **+**;
- a **chart** only where the topic is about a chart;
- a **teaching diagram** under the concept (and, where useful, under the result): a flow, a before/after grid, a
  compare panel, a formula anatomy with each argument labelled, a join diagram, a click path, or a statistics picture
  drawn from the topic's own data (histogram, box plot, normal curve, scatter, waterfall, funnel, treemap). Every talk-only
  topic has one, so no topic is text only. For the newer chart types the diagram is a "what you should see"
  preview of the chart the tutor inserts live;
- **more than one summary** where it helps: for example 1.1.5 summarises the same 40 admissions by ward, by diagnosis
  and by age band; 2.10.1 shows the same 80 orders by zone, category and month; the KPI topics (3.6.20-3.6.22) split
  each KPI by year, ward or faculty; 4.7.3 adds the change in naira and in %;
- **CONCLUSION** last: what the table's result means, linked back to the concept (for example 1.1.5 summarises 40
  raw admissions into a ward table and concludes that Mahogany's long stays are why we analyse data). Its numbers are
  the same values as the answer cells, so the conclusion always matches the table;
- **WHY IT MATTERS**, **COMMON MISTAKE** and **TIP** rows only where a topic genuinely has one worth saying: a real
  trap, a concrete shortcut, or a consequence the conclusion does not already give. Most topics have one such row or
  none (W1 120, W2 185, W3 136, W4 126 rows across 528 topics).

Each module sheet ends with a **KEY POINTS** box: three to five lines that recap the module.

Talk-only topics have the concept and an **IN PRACTICE** line instead of a table. Power Query, PivotTable and Data Model steps are always done live, so no
PivotTables or queries are stored in the files. `Week3_Data` holds `shop.db` and the setup script that creates it, used by the
SQL topics (customers, products, stores and 30 orders); every expected SQL result was produced by actually running the
query. Every number quoted in a note or a "You should see" line is calculated from the same data, so the text always
matches the table. The newer Excel chart types
(waterfall, funnel, treemap, histogram, box and whisker) and sparklines are inserted live from the small table
provided, which is exactly the click being taught.

## The Section Examples workbooks (01)
On every module sheet, each slide mini-section has:
1. a **TUTOR block** with the same number and title as the slide: short notes, the slide's table, and one or more
   **PRACTICAL** boxes with numbered steps the tutor does live, plus a **worked example** table on real data (what we
   work out, the formula as text, the live result, what it tells us);
2. straight after it, a **YOUR TURN block**: questions that repeat the practical with one thing changed ("Same steps: …
   for 2024 / for the South-West zone / for Obeche ward …"). Students answer in the white cell in column I; column J
   marks it at once.

Answers appear only on the **Solutions** sheet (the last tab). The **Start_Here** tab lists every sheet in teaching order
with its data. The gold box at the top of each sheet names the data as **File › Sheet › Table** (or the
`Module_M.m_Files` folder next to the workbook).

| Week | Module sheets | Mini-sections | Questions | Questions per mini-section | Fewest in one mini-section | Worked examples | Practical steps | Tables | Charts |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 111 | 1,019 | 9.2 | 4 | 148 | 384 | 126 | 0 |
| 2 | 12 | 175 | 2,134 | 12.2 | 9 | 747 | 1,210 | 68 | 4 |
| 3 | 11 | 124 | 1,177 | 9.5 | 8 | 348 | 697 | 132 | 10 |
| 4 | 15 | 118 | 1,052 | 8.9 | 7 | 236 | 496 | 137 | 7 |
| 5 | 9 | 78 | 697 | 8.9 | 8 | 156 | 324 | 86 | 5 |
| **Total** | **56** | **606** | **6,079** | | | **1,635** | **3,111** | **549** | **26** |

Progression: no question uses a function before the slides and a worked example have taught it. Weeks 1-4 build on each
other; Week 5 uses Weeks 1-4 skills only.

## Assignments (02) and answer keys (03)
| Assignment | Tasks | Questions (marks) | Data |
|---|---|---|---|
| Week 1 · SuperMart Q1 2025 store review | 5 | 46 (64) | inside the workbook |
| Week 2 · Mercyland admissions: import, clean, summarise | 4 | 36 (52) | `Assignment_Files › Mercyland_EMR_Export_2023.csv` |
| Week 3 · Mercyland: SQL, Data Model and PivotTables | 5 | 35 (52) | `Assignment_Files › Mercyland_Hospital.db` |
| Week 4 · statistics, forecasting, what-if, ethics | 5 | 32 (50) | inside the workbook |

Each answer key has the same sheets with every answer filled in, plus a Solutions tab.

## Week 5: capstones and projects
**Capstones (tutor demonstrations, modules P.3-P.5)**, each with an instructor brief (PDF), a solution workbook and its data:
- **Capstone 1, SuperMart Stores:** FY2025 sales ₦733,215,255 at a 12.74% margin (13.43% in FY2024); margin bridge
  rate −1.19 / mix +0.51 points; the Furniture discount-cap what-if is worth about ₦17.7m-₦18.0m. Distinct orders and
  customers use `=COUNTA(UNIQUE(…))`.
- **Capstone 2, Kingsway University:** 72.8% progression (4,249 of 5,840); 1,591 students at risk (triggers 868 low
  score / 324 low attendance / 399 both). The adviser list is one live
  `=SORT(FILTER(tStudents[[Matric_No]:[Lecture_Attendance_Pct]],tStudents[At_Risk]="Yes"),6,1)`, lowest exam score
  first, that resizes when the thresholds change.
- **Capstone 3, Mercyland Specialist Hospital (2023):** 12,626 admissions, 86.9% occupancy, ALOS 5.0 days, 8.7%
  readmission. P90 length of stay by ward uses `=PERCENTILE.INC(FILTER(tAdm[los_days],tAdm[ward]=[@ward]),0.9)`
  (Iroko 9, Obeche 7, Mahogany 14, Baobab 11 days).

**Student projects (04)**, each with a brief (PDF), a `Data` folder and a workbook (milestones M1-M4):
| Project | Topic |
|---|---|
| `Project_1_SuperMart_Online_SQL` | SQL analysis of the SuperMart online marketplace (with `SuperMart_Online.db` and a SQL template) |
| `Project_2_AtlanticPearl_Hotel` | Hotel bookings and cancellations |
| `Project_3_Mercyland_Diabetes_Screening` | Diabetes screening clinic data |
| `Project_4_Talent_Salary_Benchmark` | Salary survey benchmark |

## Datasets
All datasets are original and generated from fixed seeds: SuperMart Stores (12 stores, sales 2022-2025), SuperMart
Online (marketplace database), Mercyland Specialist Hospital (admissions 2019-2024 and bed census), Kingsway University
(student registry and results), Atlantic Pearl Hotel (bookings) and the ETEH Talent salary survey. Learners get exactly
the files each exercise needs, copied into that exercise's own folder.

Naming standard:
- Slides `ETEH_Week<N>_Slides_<Topic>.pptx`; workbooks `ETEH_Week<N>_Section_Examples.xlsx`,
  `ETEH_Week<N>_Assignment.xlsx`, `ETEH_Week<N>_Assignment_Answer_Key.xlsx`.
- Attached files in `Module_<M.m>_Files/` next to the workbook; assignments use `Assignment_Files/`, projects use `Data/`.
- Capstones `Capstone_<n>_<Org>/ETEH_Capstone<n>_Solution.xlsx` and `ETEH_Capstone<n>_Instructor_Brief.pdf`; projects
  `Project_<n>_<Org>_<Subject>/ETEH_Project<n>_Brief.pdf` and `ETEH_Project<n>_Workbook.xlsx`.
- Data files `<Org>_<Subject>[_<Period>][_<STATE>]`, for example `SuperMart_Sales_2025_DIRTY.csv`.
- A data sheet `Data_<Name>` holds one Excel table `t<Name>` starting in A1; a two-digit suffix is the year
  (`tStores25` = 2025).

## Checks
- `excel_compat.py`: 0 repair problems and 0 Excel 2021 warnings in all 30 workbooks (Tutor Practicals, Section
  Examples, assignments, answer keys, capstone solutions, project workbooks and keys, attached workbooks). It also checks that no spilling
  formula runs into a merged cell or a table.
- `check_xml.py`: OK on every rebuilt workbook.
- `check_formulas.py`: 0 formula problems in all 35 workbooks of the pack. It reads every stored formula, chart range,
  conditional format and drop-down list the way Excel 2021 does: LET names stored as `_xlpm.`, Excel 2021 functions
  stored with their `_xlfn.` prefix, argument counts, table and column names, sheet references, and no `@` left over
  in a chart range.
- `check_structure.py`: 0 structural problems in all 35 workbooks: every number format code is valid, no merged
  ranges overlap each other or a table, every table header matches its column name, and every drop-down list is valid
  (no item holds a comma or a quote, and no choice has been split in two at a comma). These are the things that make
  Excel 2021 offer to repair a file.
- Every workbook in the pack shows the cell gridlines on every sheet: Tutor Practicals, Section Examples, Assignments,
  Answer Keys, Capstone solutions and Project workbooks.
- `verify_xlsx.py` recalculates every formula on its own and compares the result with the value stored in the file.
  The Excel 2021 functions (XLOOKUP, FILTER, UNIQUE, SORT, SORTBY, SEQUENCE) are recalculated too, and for a formula
  that spills, every cell of the spill range is compared, not just the first one:
  - Week 2 Section Examples: 4,434 match, 0 mismatches, 0 cells left unchecked. All 11 Excel 2021 formulas match.
  - Week 5 Section Examples: 1,515 match, 0 mismatches.
  - Capstone 1: 224 match, 0 mismatches (both COUNTA(UNIQUE) formulas match).
  - Capstone 2: 79,037 match, 0 mismatches. The adviser list is 14,319 Excel 2021 cells (3 formulas and 14,316
    spilled cells), and every one matches.
  - Capstone 3: 213 match, 0 mismatches (all 4 PERCENTILE.INC(FILTER) cells match).
  - Tutor Practicals: Week 1 142 match, Week 2 205 match (52 Excel 2021 cells incl. 39 spilled cells), Week 3 86
    match (20 Excel 2021 cells), Week 4 100 match; 0 mismatches in all four. `check_xml.py` OK on all four.
  - The cells the checker cannot recalculate are FORMULATEXT cells (which only display a formula), TODAY/NOW (their
    value changes every day), one FORECAST.ETS cell in the Week 4 practicals and two SUMPRODUCT(--EXACT(…)) cells in
    the Week 2 and Week 3 practicals (their answers were worked out separately). Excel calculates them when the file
    opens (every workbook is set to recalculate fully on load).
  - The Capstone 2 adviser list also stores the real spilled values in the file, so viewers that do not recalculate
    (for example a phone preview) show the list instead of zeros.
- `selftest.py`: right answers are marked ✓ everywhere the checker can calculate; wrong answers are never marked ✓.
- `v4_progression.py`: no question uses a function before it has been taught. `v4_dupchk.py`: no question gives away a
  worked example, and no formula repeats within a week.
- `lint_v3.py`: 0 issues on all five decks. Every deck's topic list matches its workbook's mini-sections one for one
  (111, 175, 124, 118 and 78), and every roadmap row names a sheet that exists in the workbook.

## Build
All files are generated by the scripts in `_build/` at the repository root.
```
python3 _build/01_build_datasets.py              # source data -> _build/_stage/source (not shipped in the pack)
python3 _build/12_tutor_practicals.py 1 2 3 4     # Tutor Practicals (content in _build/prac/w<N>*.py)
python3 _build/10_learner_workbooks.py 1 2 3 4 5 # Section Examples workbooks (content in _build/learn/v4w<N>*.py)
python3 _build/11_learner_assignments.py         # assignments + answer keys, Weeks 1-4
python3 _build/04_proj_i1.py  (i2, i3, s1-s4)    # capstone solutions and briefs, student projects and keys
python3 _build/07_v3_week1_deck.py  (week2 … week4, capstone)  && python3 _build/rev/lint_v3.py N
python3 _build/rev/excel_compat.py               # repair / Excel 2021 scan of every workbook
python3 _build/prac/check_formulas.py <workbook.xlsx …>   # every stored formula as Excel 2021 reads it
python3 _build/prac/check_structure.py <workbook.xlsx …>  # number formats, merges, tables, drop-down lists
python3 _build/verify_xlsx.py <workbook.xlsx>    # every formula recalculated against its cached value
python3 _build/learn/selftest.py <workbook.xlsx> # right answers marked ✓, wrong answers never ✓
```
