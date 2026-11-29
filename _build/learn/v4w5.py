"""Edition 4 · Week 5 (Capstone) Section Examples: every mini-section = TUTOR block, then YOUR TURN; answers only on Solutions.

Progression for Week 5 (Weeks 1-4 skills assumed; no new functions)
    P.1 - P.2   the seven-stage lifecycle and source governance, worked on the SuperMart ledger and the dirty returns
    P.3         Capstone 1 SuperMart: headline, cleaning log, measures, baskets, discount bands, SKUs, stores, what-if
    P.4         Capstone 2 Kingsway: registry cleaning, the progression rule, at-risk triggers, drivers, intervention
    P.5         Capstone 3 Mercyland: reconciliation, occupancy in bed-days, length of stay, readmission intervals, escalation
    P.6         workbook QA: README, reconciliation table, refresh checks, edge cases and sign-off
    P.7         the executive defence: the evidence behind every answer, computed live
    P.8         portfolio, anonymisation (small-cell suppression) and CV numbers that are defensible
    P.9         interview drills (live Excel test, SQL results checked in Excel) and the roadmap
Excel 2019 safety: no live FILTER / UNIQUE / XLOOKUP / SORT / LET; no PivotTable or slicer parts written into the file.
"""
from __future__ import annotations

from v4kit import Kit
import v4w5k as K

MODS = [
    ("P.1", "P.1 Project Lifecycle", "The Seven-Stage Project Lifecycle",
     "Why a lifecycle matters, scoping, acquisition, cleaning, modelling, visualisation, verification, handover, quality "
     "gates, time-boxing, stakeholders and the post-project review, each worked on the SuperMart data.", ("v4w5a", "m51")),
    ("P.2", "P.2 Source Register", "Source Governance, Citation and Capstone Delivery",
     "The source register, before and after states, citation, licence and privacy, reproducibility and the "
     "evidence-to-decision handoff.", ("v4w5a", "m52")),
    ("P.3", "P.3 Capstone1 SuperMart", "Capstone 1: SuperMart Retail Analytics",
     "The brief, data inventory, cleaning the POS returns, the measures, basket analysis, margin erosion, slow movers, the "
     "dashboard numbers, the insight memo what-if and the verification checks.", ("v4w5b", "m53")),
    ("P.4", "P.4 Capstone2 Kingsway", "Capstone 2: Kingsway University Progression",
     "The brief, the registry inventory and cleaning, the progression rule, where risk concentrates, the at-risk list, the "
     "intervention estimate, the drivers, the Senate paper and the verification checks.", ("v4w5c", "m54")),
    ("P.5", "P.5 Capstone3 Mercyland", "Capstone 3: Mercyland Hospital Operations",
     "The brief, the database inventory, extraction and reconciliation, occupancy in bed-days, length of stay, readmission "
     "with 95% intervals, the escalation rule, the dashboard, the board pack and verification.", ("v4w5d", "m55")),
    ("P.6", "P.6 Workbook QA", "Workbook QA and Testing",
     "Why QA, the 00_README standard, reconciliation tests, refresh and dependency tests, the edge-case audit and release "
     "sign-off.", ("v4w5e", "m56")),
    ("P.7", "P.7 Executive Defence", "The Ten-Minute Executive Defence",
     "What the panel assesses, the ten-minute structure, the live demo, prepared answers, handling challenge, translating "
     "technical choices, closing for a decision and reflection.", ("v4w5e", "m57")),
    ("P.8", "P.8 Portfolio & CV", "Portfolio, Anonymisation and CV",
     "Portfolio headlines, the write-up, anonymising artefacts, packaging files, CV bullets, describing tools honestly, "
     "LinkedIn, portfolio questions and keeping the portfolio current.", ("v4w5f", "m58")),
    ("P.9", "P.9 Interviews & Roadmap", "Technical Interviews and the Roadmap Beyond Excel",
     "Interview formats, the live Excel test, SQL screens checked in Excel, explaining your process, STAR stories and the "
     "roadmaps to Power BI, SQL and Python.", ("v4w5f", "m59")),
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
