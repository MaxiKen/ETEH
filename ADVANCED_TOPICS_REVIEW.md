# Advanced mini-sections: review list (Edition 3.3 numbering)

> **Status (Edition 3.4): done.** All 25 "Remove" topics are removed and every file that used them has been updated
> (see the Edition 3.4 section of `ETEH_Bootcamp_Pack/README.md`). "Your call" and "Keep" topics are unchanged.
> Topic numbers below are the Edition 3.3 numbers; later topics in each module have moved up to close the gaps.

Mark each line **K** (keep) or **R** (remove). The modules themselves stay in every case; only mini-sections go.
My recommendation is in the third column. "Your call" means it is borderline: useful, but not essential for a beginner.
"Used by" lists the files that would need a small edit if the mini-section is removed.

## Week 1: Foundations (111 topics)
Week 1 has no truly advanced topics. These are the only borderline ones:

| Topic | Why it is borderline | Recommendation | Used by |
|---|---|---|---|
| 1.3.4 Connecting to Files, Folders and Databases | Database connections come only in Weeks 2–3 | Keep as a one-slide overview | – |
| 1.5.10 Backstage View and Workbook Properties | Low value for analysis | Your call | – |
| 1.5.17 Customising the Excel Interface | Low value for analysis | Your call | – |
| 1.6.14 Find & Replace, Go To Special and Data Validation | Go To Special and Data Validation are intermediate | Keep | W1 workbook |

## Week 2: Power Query, Functions, Pivots (175 topics)
| Topic | Why it is advanced | Recommendation | Used by |
|---|---|---|---|
| 2.1.8 Locale and Encoding Traps (UTF-8, Windows-1252) | Encoding is technical | Keep: dd/mm dates matter in our files | W2 cleaning |
| 2.3.7 Using Parameters for Paths and Credentials | Parameters are an advanced Power Query feature | **Remove** | – |
| 2.4.5 Advanced Practical: Audit-Ready Refresh | Labelled advanced; it audits the refresh | **Remove** | W2 workbook (2.4 sheet) |
| 2.8.12 AGGREGATE | Uses an array-division trick | **Remove** | Capstone 3 (P90 length of stay → switch to PERCENTILE.INC + FILTER) |
| 2.8.29 IFNA | IFERROR already covers it | **Remove** | – |
| 2.8.30 SWITCH | IFS already covers it | **Remove** | – |
| 2.8.48–2.8.49 TEXTBEFORE / TEXTAFTER | Excel 365 only | Your call | W2 workbook |
| 2.8.53 DATEDIF | Hidden, undocumented function | Your call | – |
| 2.8.59–2.8.60 INDEX / MATCH | XLOOKUP replaces them | Your call: employers still ask about INDEX/MATCH | – |
| 2.8.65 LET | Naming variables inside a formula is advanced | **Remove** | – |
| 2.9.5 let Expressions, 2.9.7 Advanced Editor, 2.9.10 Table Functions in M | The deepest part of M | Keep at reading level (you asked to keep M; 3.4/3.6 show M lines) | – |
| 2.10.18 Calculated Fields and Calculated Items | They do not work on Data Model PivotTables, and Week 3 now uses ratios beside the PivotTable (3.6.12) | **Remove** | – |

## Week 3: Databases, Power Query, Data Model, Dashboards (134 topics)
| Topic | Why it is advanced | Recommendation | Used by |
|---|---|---|---|
| 3.1.10 Indexes and Query Performance | Database tuning | **Remove** | – |
| 3.1.11 Views | Stored queries | Keep: the 3.1–3.2 queries use the view v_order_lines | SQL examples |
| 3.1.13 Fact Tables and Dimension Tables | Repeated in 3.5.3–3.5.4 | **Remove** (duplicate) | – |
| 3.1.14 OLTP versus OLAP | Jargon | **Remove** | W3 workbook (1 question) |
| 3.3.3 DSN versus DSN-less Connections | ODBC set-up detail | **Remove** | W3 workbook (1 question) |
| 3.3.5 Authentication and Credential Security | SQLite has no password | Your call (could be one line in 3.3.4) | – |
| 3.3.8 Troubleshooting ODBC Errors | Technical | Keep: practical when the connection fails | – |
| 3.6.19 Empty Cells and Items with No Data | Minor PivotTable option | **Remove** | – |
| 3.7.17 Bubble Chart | Rarely used | **Remove** | W3 workbook (3.7 sheet) |
| 3.7.18 Radar Chart | Rarely used, easily misread | **Remove** | W2, W3 workbooks |
| 3.7.22 Treemap Chart | Niche | Your call | W2, W3 workbooks |
| 3.7.23 Sunburst Chart | Niche, hard to read | **Remove** | – |
| 3.8.13 Interaction Design and Drill-Down | Design theory | Your call | – |
| 3.8.16 Web and Mobile Viewing | Publishing detail | **Remove** | – |
| 3.8.18 Dashboard Performance | Optimisation | **Remove** | – |
| 3.10.5 "Advanced practical": reconcile a governed dashboard | The name says advanced, but it is a simple reconciliation | Keep (rename "Practical") | – |

If 3.7.17, 3.7.18 and 3.7.23 go, the 3.7 title changes from "17 Excel Chart Types" to "14".

## Week 4: Statistics, Forecasting, What-If, AI (124 topics)
| Topic | Why it is advanced | Recommendation | Used by |
|---|---|---|---|
| 4.2.2 Normal Distribution | NORM.DIST is a statistics concept | Your call | – |
| 4.2.7 Standardising Multi-Measure Comparisons | Composite scores from z-scores | **Remove** | – |
| 4.2.8 Detecting Anomalies Systematically | Repeats 4.1.9 and 4.2.6 | **Remove** | – |
| 4.3.4 Building a Correlation Matrix in Excel | Overlaps 4.3.3 | Your call (merge into 4.3.3) | – |
| 4.3.8 Simpson's Paradox | Advanced statistics idea | **Remove** | W4 workbook, Student Project 2 (text) |
| 4.4.5 Residual Analysis | Model diagnostics | **Remove** | W4 workbook, W4 assignment |
| 4.6.7–4.6.8 Scenario Manager and Scenario Summary Reports | Older tool; data tables do most of the job | Your call | W4 workbook, W4 assignment |
| 4.6.9–4.6.10 Enabling Solver, Formulating an Optimisation Problem | Optimisation | **Remove** (4.6 title loses "and Solver") | W4 workbook, W4 assignment, Capstone deck P.8 skills line |
| 4.10.6 Recording a Macro, 4.10.7 Documenting Automation | Automation / VBA | Your call (4.10 title loses "Light Automation") | – |
| 4.14.4 Uncertainty and Missing Data (95% intervals) | Statistics | Keep: Capstone 3 needs it | Capstone 3 |
| 4.14.5 Advanced practical: benchmark decision memo | Labelled advanced | Your call | – |

## Week 5: Capstone and Career (80 topics)
| Topic | Why it is advanced | Recommendation | Used by |
|---|---|---|---|
| P.2.5 Advanced capstone: evidence-to-decision handoff | The name says advanced; it is a checklist | Keep (rename) | – |
| P.3.5 Basket Analysis | Order-level analysis | Your call | Capstone 1 |
| P.3.6 Margin Erosion Analysis (rate/mix decomposition) | Rate/mix decomposition is advanced finance analysis | Keep the topic, but simplify to a discount-band comparison | Capstone 1, P.3 and P.8 slides |
| P.4.7 Quantifying the Intervention | What-if estimate | Keep: now uses the simple SLOPE | Capstone 2 |
| P.5.6 Readmission Analysis and Safety (95% intervals) | Statistics | Keep: taught in 4.14.4 | Capstone 3 |
| P.6.4 Stress Testing with Larger and Messier Data | QA engineering | **Remove** | – |
| P.6.7 Performance Testing | QA engineering | **Remove** | – |

## Summary of my recommendations
- **Remove (25 mini-sections):**
  - Week 2: 2.3.7, 2.4.5, 2.8.12, 2.8.29, 2.8.30, 2.8.65, 2.10.18
  - Week 3: 3.1.10, 3.1.13, 3.1.14, 3.3.3, 3.6.19, 3.7.17, 3.7.18, 3.7.23, 3.8.16, 3.8.18
  - Week 4: 4.2.7, 4.2.8, 4.3.8, 4.4.5, 4.6.9, 4.6.10
  - Week 5: P.6.4, P.6.7
- **Your call (18):**
  - Week 1: 1.5.10, 1.5.17
  - Week 2: 2.8.48–49, 2.8.53, 2.8.59–60
  - Week 3: 3.3.5, 3.7.22, 3.8.13
  - Week 4: 4.2.2, 4.3.4, 4.6.7–4.6.8, 4.10.6–4.10.7, 4.14.5
  - Week 5: P.3.5
- **Keep, though advanced:**
  - Week 1: 1.3.4, 1.6.14
  - Week 2: 2.1.8; the M topics 2.9.5, 2.9.7, 2.9.10
  - Week 3: 3.1.11, 3.3.8, 3.10.5
  - Week 4: 4.14.4
  - Week 5: P.2.5, P.4.7, P.5.6
  - Simplify, not remove: P.3.6
