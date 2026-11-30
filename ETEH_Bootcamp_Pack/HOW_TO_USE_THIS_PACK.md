# How to use the ETEH Bootcamp Pack

## Before you start (once)
1. Unzip the **whole** pack to one place, for example `C:\ETEH\`. Keep the folders exactly as they are. Every workbook
   looks for its files in the folder **next to it**, so never move a workbook out of its `Week_N` folder.
2. **Software**
   - **Excel 2021 on Windows** (Excel 2024 and Microsoft 365 work too). The workbooks use Excel 2021 functions live:
     XLOOKUP, FILTER, UNIQUE, SORT, SORTBY and SEQUENCE. Every workbook opens with no "repair" or "can't load some
     content" message. Power Query is built in (Data › Get Data).
   - **Week 3:** DB Browser for SQLite (free). Install the SQLite ODBC driver only if you want to try module 3.3.
   - Only two functions on the slides are newer than Excel 2021: TEXTBEFORE and TEXTAFTER (Microsoft 365 / Excel 2024).
     The workbook shows their result as a typed value and teaches the LEFT/MID + FIND method that works in Excel 2021.
3. The pack has five slide decks (one per week) and five folders:

| Item | What it is | Who uses it | When |
|---|---|---|---|
| `ETEH_Week1_Slides_Foundations.pptx` … `ETEH_Week5_Slides_Capstone_Career.pptx` | The lessons, module by module | Everyone | First, for every module |
| `00_Tutor_Practicals` | Quick class demos: one example per slide topic, realistic data, plus `WeekN_Data` folders of real files to import (Weeks 1-4) | Tutor | **In class, when time is short** |
| `01_Section_Examples` | Class workbook: one sheet per module, tutor examples and student questions | Tutor and students | **During and after each module** |
| `02_Assignments` | Graded assignment (Weeks 1-4) | Students | **At the end of each week** |
| `03_Instructor_Projects` | Assignment answer keys, capstone solutions, project answer keys | **Tutors only** | Marking and class demos |
| `04_Student_Projects` | The four final projects | Students | **Week 5** |

| Week | Slide deck | Section Examples workbook | Module sheets |
|---|---|---|---|
| 1 | `ETEH_Week1_Slides_Foundations.pptx` | `01_Section_Examples › Week_1 › ETEH_Week1_Section_Examples.xlsx` | 1.1 to 1.9 |
| 2 | `ETEH_Week2_Slides_PowerQuery_PivotTables.pptx` | `01_Section_Examples › Week_2 › ETEH_Week2_Section_Examples.xlsx` | 2.1 to 2.11 (2.8 is split into 2.8A and 2.8B) |
| 3 | `ETEH_Week3_Slides_Databases_Dashboards.pptx` | `01_Section_Examples › Week_3 › ETEH_Week3_Section_Examples.xlsx` | 3.1 to 3.10 (3.6 is split into 3.6A and 3.6B) |
| 4 | `ETEH_Week4_Slides_Statistics_Forecasting_AI.pptx` | `01_Section_Examples › Week_4 › ETEH_Week4_Section_Examples.xlsx` | 4.1 to 4.14, plus the `4.10 Audit Case` sheet |
| 5 | `ETEH_Week5_Slides_Capstone_Career.pptx` | `01_Section_Examples › Week_5 › ETEH_Week5_Section_Examples.xlsx` | P.1 to P.9 |

---

## Short on time? The 00 folder (Tutor Practicals, Weeks 1-4)
`00_Tutor_Practicals › ETEH_WeekN_Practicals.xlsx` follows the slides one for one (same topic numbers, same order).
It is a tutor-only demo script: no learner questions or exercises. Copy the whole `00_Tutor_Practicals` folder to the
class laptop, because the **`WeekN_Data`** folder next to each workbook holds the real files the topics import.
Week 1 and Week 2 topics also have a purple **INTERACTIVE** block: change the blue cell, let the class predict, and the green
cells react; its numbered steps end with a reset (`Start_Here › INTERACTIVE MENU` links to every block).
For each topic: read the **CONCEPT** (term and meaning). Where there is a green **PRACTICAL** block, follow its numbered
steps: insert a new sheet, import the named file onto it (CSV, TXT, PDF, web page, folder, workbook or database),
show the result, delete the sheet and its query, then explain from the topic's rows on the week sheet. Where there is
a table, **THE DATA** line says what it shows; type the formula into the **yellow TYPE HERE** cell and compare with
the grey **Answer**. For mouse work, follow **Do → You should see**. Short of time? Click the **+** in the left
margin to open the finished formula or the finished result. Finish with the **CONCLUSION** (talk-only topics have an
**IN PRACTICE** line instead). **WHY IT MATTERS**, **COMMON MISTAKE** and **TIP** rows appear only where a topic has one
worth saying; each sheet ends with a **KEY POINTS** recap. Learner exercises stay in `01_Section_Examples` (the YOUR
TURN questions).

---

## Every module (Weeks 1 to 5): slides, then the module's sheet
1. **Open the workbook** for the week. The first time each week, read the **Start_Here** tab. It lists every sheet in
   teaching order, the data each sheet uses and the question types.
2. **Go to the sheet with the module's number** (for example `2.3 Connect & Combine`). Each sheet asks only about that
   module and the ones before it, nothing later.
3. **Read the gold box at the top of the sheet:**
   - **You learned:** a reminder of the module.
   - **Data to use:** where the data is, as **File › Sheet › Table**, for example
     `ETEH_Week2_Section_Examples.xlsx › Data_Stores › tStores`. The data tabs (`Data_…`) are near the end of the workbook.
   - **Files folder** (some modules only): the folder of attached files, for example `Module_2.3_Files`. It sits **next to
     the workbook** in the same `Week_N` folder. Questions name each file the same way, for example
     `Module_2.3_Files › SuperMart_Sales_2025_DIRTY.csv`.
4. **Work down the sheet one mini-section at a time.** Every mini-section on the slides (for example `2.3.4`) has, in order:
   - **TUTOR block** (same number and title as the slide). Short notes and the slide's table, then one or more
     **PRACTICAL** boxes: numbered steps the tutor does live while everyone follows, and a **Worked example** table on
     real data. Each worked row shows *What we work out*, *What we type* (the formula as text), the live *Result* and
     *What it tells us*.
   - **YOUR TURN block**, straight after the tutor block. Questions that repeat the practical with one thing changed
     (another year, zone, store, category, ward …). "Same steps:" at the start of a question means "do exactly what the
     tutor just did, with this change". Each question names the file, sheet and table to use.
5. **Answer in the white cell with the gold border (column I, "Your answer").**
   - Multiple choice, Yes/No and True/False: pick from the drop-down list.
   - Short answer: type one word or phrase.
   - Number: do the task in Excel (a formula, a Power Query step, a PivotTable, a query), then type **only the result**.
     Do not type the formula into the answer cell.
6. **Check yourself:** column J shows ✓ Correct or ✗ Try again straight away. Try again before looking anything up.
7. **Only when you have tried:** open the **Solutions** tab (the last tab). It is the only place answers appear. It gives
   every answer, a one-line explanation and, for numbers, the formula that produces it.
8. Move on to the next mini-section, then the next module. Repeat.

### Which modules have a files folder
| Week | Files folders (next to the workbook) | All other sheets use |
|---|---|---|
| 1 | none | the `Data_…` tabs inside the workbook |
| 2 | `Module_2.1_Files`, `Module_2.2_Files`, `Module_2.3_Files`, `Module_2.4_Files`, `Module_2.5_Files`, `Module_2.6_Files`, `Module_2.9_Files`, `Module_2.11_Files` | the `Data_…` tabs |
| 3 | `Module_3.1_Files` (schema), `Module_3.2_Files` (the two `.db` databases and the SQL examples), `Module_3.4_Files`, `Module_3.10_Files` | the `Data_…` tabs |
| 4 | `Module_4.14_Files` (the monthly sales bulletin PDF) | the `Data_…` tabs |
| 5 | none (all capstone data is on the `Data_…` tabs) | the `Data_…` tabs |

---

## End of each week: the 02 folder (assignment, Weeks 1-4)
1. Finish all of that week's module sheets first.
2. Open `02_Assignments › Week_N › ETEH_WeekN_Assignment.xlsx` and **save a copy with your name** (for example
   `ETEH_Week2_Assignment_AdaObi.xlsx`) in the same folder.
3. Read **Start_Here**, then do the tasks in order (`T1`, `T2`, …). Each task's gold box tells you the data to use, in the
   same **File › Sheet › Table** form.
   - **Week 2:** task T1 imports `Assignment_Files › Mercyland_EMR_Export_2023.csv`.
   - **Week 3:** you query `Assignment_Files › Mercyland_Hospital.db` in DB Browser for SQLite.
   - **Weeks 1 and 4:** all the data is inside the workbook.
   - Later tasks use a clean copy of the data that is already inside the workbook, so a slip in an early task does not
     spoil the rest.
4. The **Marks** column shows what each question is worth (2 for a number or Excel task, 1 for anything else). The
   assignment has no Solutions tab. Your tutor marks it with the answer key.
5. Submit the saved file to your tutor.

---

## Week 5: capstone and projects (01, then 04)
1. **Learn and practise:** work through the Week 5 slides with `01_Section_Examples › Week_5 ›
   ETEH_Week5_Section_Examples.xlsx`. It works exactly like Weeks 1 to 4: a TUTOR block for every mini-section
   (P.1.1 to P.9.8), each followed by its YOUR TURN block, and the Solutions tab.
   - P.3, P.4 and P.5 work Capstones 1-3 live on the data tabs (`tSM`, `tStores`, `tBasket`, `tSKU`, `tReturns`,
     `tStudents`, `tRegistry`, `tAtRiskTop20`, `tAdmissions`, `tCensus`), using Weeks 1-4 skills only.
   - P.6 to P.9 are practical too: reconciliation and QA tests, the rate/mix defence, file names and CV bullets built from
     live numbers, and interview questions on the capstone figures.
2. **Do a project:** open `04_Student_Projects › Week_5`. Your tutor tells you which of the four projects to do. Each
   project folder holds everything for that project:

| Project folder | Topic |
|---|---|
| `Project_1_SuperMart_Online_SQL` | SQL analysis of the SuperMart online marketplace |
| `Project_2_AtlanticPearl_Hotel` | Hotel bookings and cancellations |
| `Project_3_Mercyland_Diabetes_Screening` | Diabetes screening clinic data |
| `Project_4_Talent_Salary_Benchmark` | Salary survey benchmark |

| Open in this order | What it is |
|---|---|
| 1. `ETEH_ProjectN_Brief.pdf` | The client, the questions, the rules and the marking scheme. Read it fully first. |
| 2. `Data` folder | The raw data you must clean and analyse. Project 1 also has `SuperMart_Online.db`. |
| 3. `ETEH_ProjectN_Workbook.xlsx` | Where you answer: `00_Cover` (your name), then milestones `M1` to `M4` in order, and `99_Marks` (your score summary). |
| 4. `ETEH_Project1_SQL_Template.sql` (Project 1 only) | Write your SQL here, one query under each question. |

3. Do the milestones in order: **M1** cleans or audits the data, **M2** and **M3** analyse it, **M4** produces the
   dashboard, the memo and the slides. Submit the workbook, plus your dashboard file, memo, deck and (Project 1) the SQL
   file, then prepare the ten-minute defence (module P.7).

---

## For tutors: the 03 folder
| Folder | Use |
|---|---|
| `03_Instructor_Projects › Week_1` … `Week_4` | `ETEH_WeekN_Assignment_Answer_Key.xlsx`: the same sheets as the student assignment with every answer filled in, plus a **Solutions** tab. Use it to mark. |
| `Week_5 › Capstone_1_SuperMart_Stores`, `Capstone_2_Kingsway_University`, `Capstone_3_Mercyland_Hospital` | The three worked capstones you demonstrate in class (modules P.3, P.4 and P.5): `ETEH_CapstoneN_Instructor_Brief.pdf`, `ETEH_CapstoneN_Solution.xlsx` and the `Data` folder (Capstone 3 also has `ETEH_Capstone3_Extraction_Queries.sql`). |
| `Week_5 › Project_Answer_Keys` | `ETEH_ProjectN_Answer_Key.xlsx` for the four student projects, plus `ETEH_Project1_Answer_Key.sql`. |

The capstone solutions use Excel 2021 dynamic-array functions where they are the natural tool:
- Capstone 1 distinct orders and customers: `=COUNTA(UNIQUE(tClean25[Order_ID]))`;
- Capstone 2 adviser list (sheet 3, section 3.4): `=SORT(FILTER(tStudents[[Matric_No]:[Lecture_Attendance_Pct]],tStudents[At_Risk]="Yes"),6,1)`
  spills the at-risk students, lowest exam score first, and resizes when the thresholds change. Keep the cells below it empty;
- Capstone 3 P90 length of stay by ward: `=PERCENTILE.INC(FILTER(tAdm[los_days],tAdm[ward]=[@ward]),0.9)`.

Do not give students the 03 folder. If you share the pack with students, remove it first.

---

## One-week routine at a glance
```
Short on time:     slides  ->  00_Tutor_Practicals/ETEH_WeekN_Practicals.xlsx (one quick demo per topic)
For each module:   slides  ->  01_Section_Examples/Week_N (that module's sheet): TUTOR block -> YOUR TURN -> check column J -> Solutions only after trying
End of week:       02_Assignments/Week_N  ->  save a copy with your name  ->  submit
Tutor:             marks with 03_Instructor_Projects/Week_N answer key
Week 5:            Week 5 slides + 01/Week_5  ->  04_Student_Projects/Week_5/Project_N (Brief -> Data -> Workbook)
```
