"""Edition 4 · Week 4 Section Examples: every mini-section = TUTOR block, then YOUR TURN; answers only on Solutions.

Progression for Week 4 (Weeks 1-3 skills assumed)
    4.1 - 4.2   descriptive statistics, distributions, Pareto, percentile ranks and z-scores (one new function at a time,
                each shown in a worked example first)
    4.3 - 4.4   correlation and simple regression (CORREL, SLOPE, INTERCEPT, RSQ, FORECAST.LINEAR, STEYX)
    4.5         time series: trend, seasonal index, moving averages, FORECAST.ETS (worked example only), MAE and MAPE
    4.6         what-if: the Atlantic Pearl profit model, Goal Seek, data tables and scenarios worked as formulas
    4.7 - 4.9   storytelling, reports and slides: the numbers behind every headline, table and chart are worked live
    4.10        auditing, protection and macros on the '4.10 Audit Case' sheet
    4.11 - 4.13 AI co-pilots, verifying AI output with control totals, ethics (small counts, minimisation)
    4.14        internal benchmarks, the PDF bulletin check and the decision memo
Excel 2019 safety: no live FILTER / UNIQUE / XLOOKUP / SORT / LET / dynamic arrays; FORECAST.ETS is Excel 2016+.
"""
from __future__ import annotations

from v4kit import Kit
import v4w4k as K

MODS = [
    ("4.1", "4.1 Descriptive Stats", "Descriptive Statistics and the Analysis ToolPak",
     "Mean, median, mode, range, IQR, variance, standard deviation, coefficient of variation, percentiles and quartiles, the "
     "1.5 × IQR outlier rule and the ToolPak Descriptive Statistics, with worked examples.", ("v4w4a", "m41")),
    ("4.2", "4.2 Distributions & Z", "Distributions, Pareto, Percentiles and Z-Scores",
     "Distribution shape, the normal curve, histograms, Pareto (80/20), percentile rank, z-scores and standardising values.",
     ("v4w4a", "m42")),
    ("4.3", "4.3 Correlation", "Correlation Analysis",
     "Pearson correlation with CORREL, correlation matrices, reading scatterplots first, correlation vs causation and "
     "confounders.", ("v4w4b", "m43")),
    ("4.4", "4.4 Regression", "Linear Regression",
     "Simple regression with SLOPE, INTERCEPT and RSQ, the equation, R², prediction with FORECAST.LINEAR and the limits of "
     "a model.", ("v4w4b", "m44")),
    ("4.5", "4.5 Forecasting", "Time Series and Forecasting",
     "Trend, seasonality, moving averages, FORECAST.ETS and the Forecast Sheet, forecast accuracy (MAE, MAPE) and choosing "
     "a simple method.", ("v4w4c", "m45")),
    ("4.6", "4.6 What-If", "Goal Seek, Data Tables and Scenarios",
     "Goal Seek, one- and two-variable data tables, Scenario Manager and summaries, and documenting a model.", ("v4w4c", "m46")),
    ("4.7", "4.7 Storytelling", "Data Storytelling",
     "The three-act narrative, the headline message, message hierarchy, evidence for the audience, titles that state the "
     "finding, annotation and avoiding misleading charts.", ("v4w4d", "m47")),
    ("4.8", "4.8 Report Writing", "Report Writing and PDF Production",
     "Report structure, the executive summary, layout, table design, page setup, PDF export, version control and the review "
     "checklist.", ("v4w4d", "m48")),
    ("4.9", "4.9 Presentations", "Slide Presentations",
     "One message per slide, charts for projection, text density, visual identity, timing and handling questions.",
     ("v4w4d", "m49")),
    ("4.10", "4.10 Audit & Protect", "Formula Auditing, Protection and Light Automation",
     "Trace precedents and dependents, Show Formulas, Evaluate Formula, Error Checking, the Watch Window, protecting sheets, "
     "recording a macro and documenting it.", ("v4w4d", "m410")),
    ("4.11", "4.11 AI Co-pilots", "AI Co-pilots for Analysts",
     "What AI can and cannot do, prompt structure, schema prompts, AI for formulas, SQL and narrative, and what must never be "
     "pasted into an AI tool.", ("v4w4e", "m411")),
    ("4.12", "4.12 Verify AI", "Verifying AI Output and Handling Hallucinations",
     "Hallucinations, the verification protocol, control totals, plausible-but-wrong output, provenance and sign-off.",
     ("v4w4e", "m412")),
    ("4.13", "4.13 Ethics PII PHI", "Data Ethics, PII and PHI",
     "Personal and health data, minimisation, anonymisation and aggregation, consent and purpose, bias, retention and "
     "governance.", ("v4w4e", "m413")),
    ("4.14", "4.14 Benchmarks", "Internal Benchmarks, PDF Checks and Reconciliation",
     "Sales per m² against the chain median, checking the PDF bulletin against the ledger, periods and definitions, "
     "uncertainty and the decision memo.", ("v4w4e", "m414")),
]


def build(b):
    import importlib
    k = Kit(b)
    todo = []
    for code, sheet, title, learned, (modname, fn) in MODS:
        try:
            f = getattr(importlib.import_module(modname), fn)
        except (ModuleNotFoundError, AttributeError):
            continue                       # module not written yet (work in progress)
        todo.append((k.module(code, sheet, title, learned), f))
    K.setup(k, b)
    for m, f in todo:
        f(m, k)
    k.done()
