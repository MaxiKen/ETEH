"""Shared datasets for the tutor practicals: realistic, varied, deterministic (fixed seeds).

Every table is a pandas DataFrame. `blk()` turns one into a pkit data block (header + rows + number formats), so a
topic can show the long raw table, a slice of it, or a summary of it. Nothing here is typed by hand twice: summaries,
step texts and answers are worked out from these frames."""
from __future__ import annotations

import datetime as dt
import random

import pandas as pd

D = dt.date

# ------------------------------------------------------------------------------------------- helpers
MONEY = {"UnitPrice", "Sales", "Bill", "Rate", "Revenue", "Fee", "Amount", "MonthlySalary", "Salary", "Price", "Spend",
         "AnnualRent", "LoanAmount", "Cost", "Profit", "Budget", "Tariff", "Target", "Total_Sales", "Fees", "Income"}
PCT = {"Discount", "Attendance", "Bonus", "Margin", "Share", "Humidity", "Occupancy", "InterestRate", "Growth", "Rate_pct"}


_MONEY_K = {m.replace("_", "").lower() for m in MONEY}
_PCT_K = {m.replace("_", "").lower() for m in PCT}


def _kind(col, series):
    key = str(col).replace("_", "").lower()
    if col in MONEY or key in _MONEY_K:
        return "naira"
    if col in PCT or key in _PCT_K:
        return "pct0"
    v = next((x for x in series if x is not None and not (isinstance(x, float) and pd.isna(x))), None)
    if isinstance(v, dt.datetime) or isinstance(v, pd.Timestamp):
        return "dt" if (v.hour or v.minute) else "date"
    if isinstance(v, dt.date):
        return "date"
    if isinstance(v, int) and not isinstance(v, bool):
        vals = [x for x in series if isinstance(x, (int, float)) and not pd.isna(x)]
        return "int" if max(abs(x) for x in vals) >= 10000 else "gen"
    if isinstance(v, float):
        vals = [x for x in series if isinstance(x, (int, float)) and not pd.isna(x)]
        return "int" if all(float(x).is_integer() for x in vals) else "dec1"
    return "gen"


def _py(v):
    if v is None:
        return None
    if isinstance(v, float) and pd.isna(v):
        return None
    if isinstance(v, pd.Timestamp):
        return v.to_pydatetime() if (v.hour or v.minute) else v.date()
    if hasattr(v, "item"):
        v = v.item()
    if isinstance(v, float) and v.is_integer() and abs(v) < 1e12:
        return int(v)
    return v


def rows(df, cols=None):
    df = df[cols] if cols else df
    return [list(df.columns)] + [[_py(v) for v in r] for r in df.itertuples(index=False)]


def blk(df, cols=None, n=None, caption=None, hl=None, **kw):
    """A pkit data block from a DataFrame (optionally some columns, first n rows).
    hl: list of (row_index_in_df_order, column_name) cells to tint red (row index is 1-based within the block)."""
    d = df[cols] if cols else df
    if n:
        d = d.head(n)
    if hl:
        kw["hl"] = {(i, list(d.columns).index(c)) for i, c in hl}
    r = rows(d)
    fm = {c: _kind(c, d[c]) for c in d.columns}
    fm.update(kw.pop("fmts", {}))
    b = dict(rows=r, fmts=fm, **kw)
    if caption:
        b["caption"] = caption.format(n=len(d))
    return b


def fmts_of(df):
    return {c: _kind(c, df[c]) for c in df.columns}


def csv_lines(df, sep=",", quote_if=None, datefmt="%Y-%m-%d", caption=None):
    """A data block showing a DataFrame as the raw text lines of a CSV/TXT file (one line per cell)."""
    def cell(v):
        v = _py(v)
        if v is None:
            return ""
        if isinstance(v, dt.datetime):
            return v.strftime(datefmt + " %H:%M")
        if isinstance(v, dt.date):
            return v.strftime(datefmt)
        if isinstance(v, float):
            return f"{v:g}"
        v = str(v)
        if (quote_if and quote_if in v) or sep in v:
            return f'"{v}"'
        return v
    lines = [sep.join(map(str, df.columns))] + [sep.join(cell(v) for v in r) for r in df.itertuples(index=False)]
    b = dict(rows=[[caption or "File lines"]] + [[x] for x in lines], plain_header=True)
    return b


def summary(df, by, val, agg="sum", name=None, sort=False, total=True, nd=0):
    """Summary table as rows: one line per group (+ Total)."""
    g = getattr(df.groupby(by, sort=True)[val], agg)()
    if sort:
        g = g.sort_values(ascending=False)
    lab = name or f"{agg.title() if agg != 'sum' else 'Total'} {val}"
    out = [[by if isinstance(by, str) else " / ".join(by), lab]]
    for k, v in g.items():
        out.append([k if not isinstance(k, tuple) else " / ".join(map(str, k)), round(float(v), nd) if nd else int(round(v))])
    if total:
        tv = getattr(df[val], agg)()
        out.append(["Total" if agg == "sum" else "All", round(float(tv), nd) if nd else int(round(tv))])
    return out


def sblk(df, by, val, agg="sum", caption="Summary (information)", **kw):
    r = summary(df, by, val, agg, **{k: kw.pop(k) for k in list(kw) if k in ("name", "sort", "total", "nd")})
    kind = "naira" if val in MONEY and agg in ("sum", "mean", "max", "min") else ("dec1" if agg == "mean" else "int")
    return dict(rows=r, fmts={r[0][1]: kind}, caption=caption, **kw)


FIRST = ["Adaeze", "Babatunde", "Chinedu", "Damilola", "Emeka", "Funmilayo", "Garba", "Hauwa", "Ifeoma", "Jide", "Kemi", "Lawal",
         "Musa", "Ngozi", "Obinna", "Precious", "Rasheed", "Sade", "Tunde", "Uche", "Victoria", "Wale", "Yetunde", "Zainab",
         "Aisha", "Bolaji", "Chiamaka", "Danladi", "Efe", "Gift", "Halima", "Ikenna", "Joy", "Kunle", "Lami", "Mfon", "Nkechi",
         "Oluwaseun", "Peter", "Rukayat", "Samuel", "Temitope", "Usman", "Vivian", "Yusuf", "Zara", "Ebuka", "Folake"]
LAST = ["Okafor", "Adeyemi", "Eze", "Ogunleye", "Nwosu", "Bakare", "Musa", "Bello", "Obi", "Balogun", "Adeola", "Sani",
        "Danjuma", "Uche", "Okeke", "Etim", "Bassey", "Ojo", "Fashola", "Nnamdi", "Effiong", "Ogun", "Alabi", "Yusuf", "Abubakar",
        "Ige", "Nwankwo", "Yakubu", "Omoregie", "Okon", "Garba", "Ude", "Ekanem", "Audu", "Udo", "Agu", "Ajayi", "Ibe", "Salami"]


def names(rng, n):
    seen, out = set(), []
    while len(out) < n:
        nm = f"{rng.choice(FIRST)} {rng.choice(LAST)}"
        if nm not in seen:
            seen.add(nm)
            out.append(nm)
    return out


def _dates(rng, start, end, n):
    span = (end - start).days
    return sorted(start + dt.timedelta(days=rng.randint(0, span)) for _ in range(n))


# ------------------------------------------------------------------------------------------- retail (SuperMart)
STORES = pd.DataFrame([
    ["ST01", "Ikeja", "Lagos", "South-West", 2016, 1800], ["ST02", "Lekki", "Lagos", "South-West", 2019, 1500],
    ["ST03", "Bodija", "Ibadan", "South-West", 2018, 1200], ["ST04", "Wuse", "Abuja", "North-Central", 2017, 1650],
    ["ST05", "Garki", "Abuja", "North-Central", 2021, 1100], ["ST06", "Trans-Amadi", "Port Harcourt", "South-South", 2018, 1400],
    ["ST07", "Ogui", "Enugu", "South-East", 2020, 1000], ["ST08", "Sabon Gari", "Kano", "North-West", 2022, 1300]],
    columns=["StoreID", "Store", "City", "Zone", "Opened", "FloorSqm"])
PRODUCTS = pd.DataFrame([
    ["P01", "Android phone", "Electronics", 145000, 118000], ["P02", "Laptop", "Electronics", 520000, 455000],
    ["P03", "Blender", "Electronics", 38000, 27500], ["P04", "Power bank", "Electronics", 18500, 12000],
    ["P05", "Rice 50kg", "Groceries", 78000, 71000], ["P06", "Vegetable oil 5L", "Groceries", 16500, 14200],
    ["P07", "Noodles carton", "Groceries", 9800, 8300], ["P08", "Ankara 6 yards", "Fashion", 15000, 9500],
    ["P09", "Sneakers", "Fashion", 32000, 21000], ["P10", "Standing fan", "Home", 42000, 33000],
    ["P11", "Gas cooker", "Home", 120000, 98000], ["P12", "Mattress 6x6", "Home", 185000, 150000]],
    columns=["ProductID", "Product", "Category", "UnitPrice", "UnitCost"])


def _retail(n=80, seed=11):
    rng = random.Random(seed)
    dates = _dates(rng, D(2025, 1, 2), D(2025, 6, 28), n)
    reps = {s: names(rng, 2) for s in STORES.Store}
    out = []
    for i, d in enumerate(dates):
        st = STORES.sample(1, random_state=rng.randint(0, 10 ** 6)).iloc[0]
        pr = PRODUCTS.sample(1, random_state=rng.randint(0, 10 ** 6)).iloc[0]
        qty = rng.randint(1, 8) if pr.Category == "Groceries" else rng.randint(1, 3)
        disc = rng.choice([0, 0, 0, 0.05, 0.1])
        sales = round(qty * pr.UnitPrice * (1 - disc))
        out.append([f"SM-{1001 + i}", d, st.Store, st.City, st.Zone, pr.Category, pr.Product, qty, int(pr.UnitPrice), disc, sales,
                    rng.choice(["Card", "Transfer", "Transfer", "Cash", "POS"]), rng.choice(["New", "Returning", "Returning"]),
                    rng.choice(reps[st.Store])])
    return pd.DataFrame(out, columns=["OrderID", "OrderDate", "Store", "City", "Zone", "Category", "Product", "Qty", "UnitPrice",
                                      "Discount", "Sales", "Payment", "Customer", "SalesRep"])


RETAIL = _retail()

# ------------------------------------------------------------------------------------------- hospital (Mercyland)
WARD_RATE = {"Iroko": 25000, "Obeche": 30000, "Mahogany": 45000, "Baobab": 35000}
DIAG = {"Malaria": (2, 5, "Iroko"), "Typhoid": (3, 7, "Iroko"), "Hypertension": (3, 8, "Obeche"), "Diabetes": (4, 10, "Obeche"),
        "Pneumonia": (4, 11, "Baobab"), "Fracture": (5, 16, "Mahogany"), "Appendicitis": (3, 7, "Mahogany")}


def _hosp(n=60, seed=21):
    rng = random.Random(seed)
    out = []
    for i, d in enumerate(_dates(rng, D(2025, 1, 3), D(2025, 3, 29), n)):
        dg = rng.choice(list(DIAG))
        lo, hi, ward = DIAG[dg]
        if rng.random() < 0.2:
            ward = rng.choice(list(WARD_RATE))
        los = rng.randint(lo, hi)
        age = rng.randint(1, 85) if dg not in ("Hypertension", "Diabetes") else rng.randint(35, 85)
        bill = los * WARD_RATE[ward] + rng.choice([15000, 25000, 40000, 60000])
        out.append([f"MSH-{2001 + i}", d, d + dt.timedelta(days=los), ward, age, rng.choice(["F", "M"]), dg, los, bill,
                    rng.choice(["NHIA", "HMO", "HMO", "Out-of-pocket"]), "Yes" if rng.random() < 0.12 else "No"])
    return pd.DataFrame(out, columns=["PatientID", "AdmitDate", "DischargeDate", "Ward", "Age", "Sex", "Diagnosis", "LOS", "Bill",
                                      "Payer", "Readmitted"])


HOSP = _hosp()

# ------------------------------------------------------------------------------------------- university (Kingsway)
FAC = {"Science": ["Computer Science", "Microbiology"], "Engineering": ["Civil Eng", "Electrical Eng"], "Arts": ["English", "History"],
       "Social Sciences": ["Economics", "Mass Comm"], "Law": ["Law"]}
STATES = ["Lagos", "Oyo", "Ogun", "Kano", "Kaduna", "Rivers", "Anambra", "Enugu", "Akwa Ibom", "Plateau", "Edo", "Kwara"]


def grade(t):
    return "A" if t >= 70 else "B" if t >= 60 else "C" if t >= 50 else "D" if t >= 45 else "F"


def _univ(n=50, seed=31):
    rng = random.Random(seed)
    nm = names(rng, n)
    out = []
    for i in range(n):
        fac = rng.choice(list(FAC))
        att = round(rng.uniform(0.45, 1.0), 2)
        ca = max(5, min(30, round(rng.gauss(11 + 14 * att, 4))))
        ex = max(10, min(70, round(rng.gauss(14 + 38 * att, 9))))
        tot = ca + ex
        out.append([f"KU/22/{1001 + i}", nm[i], fac, rng.choice(FAC[fac]), rng.choice([100, 200, 300, 400]), rng.choice(["F", "M"]),
                    rng.choice(STATES), att, ca, ex, tot, grade(tot)])
    return pd.DataFrame(out, columns=["MatricNo", "Name", "Faculty", "Dept", "Level", "Sex", "State", "Attendance", "CA", "Exam", "Total",
                                      "Grade"])


UNIV = _univ()

# ------------------------------------------------------------------------------------------- hotel (Atlantic Pearl)
ROOM = {"Standard": 45000, "Deluxe": 70000, "Executive": 95000, "Suite": 150000}


def _hotel(n=50, seed=41):
    rng = random.Random(seed)
    out = []
    for i, ci in enumerate(_dates(rng, D(2025, 3, 1), D(2025, 5, 31), n)):
        ch = rng.choice(["Direct", "OTA", "OTA", "Corporate", "Walk-in"])
        lead = 0 if ch == "Walk-in" else rng.randint(1, 60)
        rt = rng.choice(list(ROOM))
        nights = rng.randint(1, 6)
        rate = round(ROOM[rt] * rng.choice([0.9, 1, 1, 1.1]), -3)
        st = "Stayed" if rng.random() > (0.3 if ch == "OTA" else 0.1) else rng.choice(["Cancelled", "Cancelled", "No-show"])
        out.append([f"AP-{5001 + i}", ci - dt.timedelta(days=lead), ci, nights, rt, ch, int(rate), rng.randint(1, 3), st, lead,
                    int(rate * nights) if st == "Stayed" else 0])
    return pd.DataFrame(out, columns=["BookingID", "BookedOn", "CheckIn", "Nights", "RoomType", "Channel", "Rate", "Guests", "Status",
                                      "LeadDays", "Revenue"])


HOTEL = _hotel()

# ------------------------------------------------------------------------------------------- staff / HR
DEPT_PAY = {"Finance": 420000, "Sales": 330000, "IT": 520000, "HR": 360000, "Operations": 300000}


def _staff(n=30, seed=51):
    rng = random.Random(seed)
    nm = names(rng, n)
    out = []
    for i in range(n):
        dp = rng.choice(list(DEPT_PAY))
        gl = rng.randint(7, 14)
        hire = D(rng.randint(2010, 2024), rng.randint(1, 12), rng.randint(1, 28))
        sal = round(DEPT_PAY[dp] * (0.6 + 0.08 * (gl - 7)) * rng.uniform(0.92, 1.08), -3)
        out.append([f"EMP-{301 + i:03d}", nm[i], dp, f"GL{gl:02d}", rng.choice(["F", "M"]), hire, rng.choice(["Lagos", "Abuja", "Port Harcourt", "Kano"]),
                    int(sal), rng.choice([0.05, 0.1, 0.1, 0.15, 0.2]), rng.randint(1, 5), "Left" if rng.random() < 0.13 else "Active"])
    return pd.DataFrame(out, columns=["StaffID", "Name", "Dept", "Grade", "Gender", "HireDate", "Location", "MonthlySalary", "Bonus", "Rating",
                                      "Status"])


STAFF = _staff()

# ------------------------------------------------------------------------------------------- market food prices (long format)
MK_BASE = {"Tomatoes (basket)": 38000, "Yam (tuber)": 3500, "Garri (paint)": 2800, "Beans (paint)": 5200, "Palm oil (25L)": 52000}
MARKETS = {"Mile 12": ("Lagos", 1.0), "Bodija": ("Oyo", 0.92), "Wuse": ("FCT", 1.08), "Kurmi": ("Kano", 0.85), "Oil Mill": ("Rivers", 1.04)}
MONTHS = ["Jan", "Feb", "Mar", "Apr"]


def _market(seed=61):
    rng = random.Random(seed)
    out = []
    for mi, mo in enumerate(MONTHS):
        for mk, (stt, f) in MARKETS.items():
            for it, base in list(MK_BASE.items())[:4]:
                p = base * f * (1 + 0.04 * mi) * rng.uniform(0.94, 1.06)
                out.append([mo, mk, stt, it, int(round(p, -2))])
    return pd.DataFrame(out, columns=["Month", "Market", "State", "Item", "Price"])


MARKET = _market()

# ------------------------------------------------------------------------------------------- deliveries (logistics)


def _deliv(n=40, seed=71):
    rng = random.Random(seed)
    riders = names(rng, 6)
    out = []
    for i, d in enumerate(_dates(rng, D(2025, 4, 1), D(2025, 4, 30), n)):
        city = rng.choice(["Lagos", "Lagos", "Abuja", "Ibadan", "Port Harcourt"])
        km = round(rng.uniform(2, 25), 1)
        prom = int(20 + km * 3)
        act = int(prom * rng.uniform(0.72, 1.3))
        fee = int(round(800 + km * 150, -1))
        st = "Failed" if rng.random() < 0.07 else ("Late" if act > prom else "On time")
        out.append([f"DL-{7001 + i}", d, rng.choice(riders), city, km, prom, act if st != "Failed" else None, fee, rng.randint(2, 5) if st != "Failed" else None, st])
    return pd.DataFrame(out, columns=["DeliveryID", "Date", "Rider", "City", "Km", "PromisedMins", "ActualMins", "Fee", "Rating", "Status"])


DELIV = _deliv()

# ------------------------------------------------------------------------------------------- mobile money


def _momo(n=50, seed=81):
    rng = random.Random(seed)
    agents = {"AG-14 Ojota": "Lagos", "AG-22 Yaba": "Lagos", "AG-31 Kubwa": "FCT", "AG-47 Kano Rd": "Kano", "AG-58 Aba Rd": "Rivers"}
    out = []
    base = dt.datetime(2025, 5, 5, 7, 0)
    for i in range(n):
        t = base + dt.timedelta(minutes=rng.randint(0, 6 * 24 * 60))
        ty = rng.choice(["Cash-in", "Cash-out", "Transfer", "Transfer", "Airtime", "Bill payment"])
        amt = {"Airtime": rng.choice([500, 1000, 2000]), "Bill payment": rng.choice([5500, 9000, 15000, 24000])}.get(ty, int(round(rng.uniform(2000, 120000), -2)))
        fee = 0 if ty in ("Airtime", "Cash-in") else (10 if amt <= 5000 else 25 if amt <= 50000 else 50)
        ag = rng.choice(list(agents))
        out.append([f"TX{90001 + i}", t.replace(second=0), ag, agents[ag], ty, amt, fee, rng.choice(["USSD", "App", "App", "POS"])])
    out.sort(key=lambda r: r[1])
    return pd.DataFrame(out, columns=["TxnID", "DateTime", "Agent", "State", "Type", "Amount", "Fee", "Channel"])


MOMO = _momo()

# ------------------------------------------------------------------------------------------- weather (monthly rainfall, temperature)
RAIN_PAT = {"Lagos": [30, 45, 100, 150, 200, 320, 260, 60, 190, 160, 70, 25], "Port Harcourt": [40, 70, 150, 220, 280, 340, 380, 360, 380, 290, 120, 40],
            "Abuja": [0, 5, 25, 80, 150, 180, 230, 260, 210, 110, 5, 0], "Kano": [0, 0, 2, 10, 50, 110, 200, 290, 130, 15, 0, 0]}
TEMP = {"Lagos": 31, "Port Harcourt": 30, "Abuja": 32, "Kano": 34}


def _rain(seed=91):
    rng = random.Random(seed)
    out = []
    mon = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    for c, pat in RAIN_PAT.items():
        for i, mm in enumerate(pat):
            rain = max(0, int(mm * rng.uniform(0.85, 1.15)))
            temp = round(TEMP[c] + (3 if c in ("Kano", "Abuja") and i in (2, 3, 4) else 0) - rain / 120 + rng.uniform(-0.6, 0.6), 1)
            hum = min(0.95, round(0.45 + rain / 600 + (0.2 if c in ("Lagos", "Port Harcourt") else 0), 2))
            out.append([c, i + 1, mon[i], rain, temp, hum])
    return pd.DataFrame(out, columns=["City", "MonthNo", "Month", "RainfallMm", "MaxTempC", "Humidity"])


RAIN = _rain()

# ------------------------------------------------------------------------------------------- 36 months of chain sales (time series)


def _monthly(seed=101):
    rng = random.Random(seed)
    season = [0.92, 0.88, 0.97, 1.0, 0.98, 0.95, 0.96, 0.99, 1.02, 1.04, 1.1, 1.29]
    out = []
    for i in range(36):
        y, m = 2023 + i // 12, i % 12 + 1
        ads = int(round(rng.uniform(1.5, 4.5), 1) * 1000000)
        base = 42 + 0.55 * i
        sales = round(base * season[m - 1] * rng.uniform(0.97, 1.03) + ads / 1e6 * 1.2, 1)
        out.append([D(y, m, 1), y, m, i + 1, sales, ads])
    return pd.DataFrame(out, columns=["Month", "Year", "MonthNo", "t", "Sales_m", "AdSpend"])


MONTHLY = _monthly()

# ------------------------------------------------------------------------------------------- farms (regression)


def _farm(n=40, seed=111):
    rng = random.Random(seed)
    out = []
    for i in range(n):
        crop = rng.choice(["Maize", "Cassava", "Rice"])
        ha = round(rng.uniform(0.5, 6), 1)
        fert = int(ha * rng.uniform(80, 260))
        rain = int(rng.uniform(700, 1500))
        base = {"Maize": 1.6, "Cassava": 9.0, "Rice": 2.2}[crop]
        y = round(ha * base * (0.55 + fert / ha / 500 + rain / 4000) * rng.uniform(0.9, 1.1), 1)
        out.append([f"F{101 + i}", rng.choice(["Benue", "Kaduna", "Niger", "Ogun", "Kebbi", "Oyo"]), crop, ha, fert, rain, rng.randint(2, 12), y])
    return pd.DataFrame(out, columns=["FarmID", "State", "Crop", "Hectares", "FertiliserKg", "RainfallMm", "Workers", "YieldTonnes"])


FARM = _farm()

# ------------------------------------------------------------------------------------------- electricity customers
BAND = {"A": (20, 209.5), "B": (16, 63), "C": (12, 50), "D": (8, 43), "E": (4, 40)}


def _power(n=30, seed=121):
    rng = random.Random(seed)
    out = []
    for i in range(n):
        b = rng.choice(list(BAND))
        hrs, tariff = BAND[b]
        h = max(1, int(hrs + rng.uniform(-3, 3)))
        kwh = int(h * 30 * rng.uniform(0.6, 1.4))
        out.append([f"MTR-{40100 + i}", rng.choice(["Ikeja", "Eko", "Abuja", "Ibadan", "Enugu"]), b, h, kwh, tariff, int(round(kwh * tariff, -1)),
                    rng.choice(["Prepaid", "Prepaid", "Postpaid"])])
    return pd.DataFrame(out, columns=["MeterNo", "Disco", "Band", "HoursPerDay", "kWh", "Tariff", "Bill", "MeterType"])


POWER = _power()

# ------------------------------------------------------------------------------------------- telecom complaints


def _telco(n=40, seed=131):
    rng = random.Random(seed)
    out = []
    base = dt.datetime(2025, 6, 2, 8, 0)
    for i in range(n):
        t = base + dt.timedelta(minutes=rng.randint(0, 13 * 24 * 60))
        cat = rng.choice(["Data", "Data", "Billing", "Network", "SIM swap", "Airtime"])
        pr = rng.choice(["Low", "Medium", "Medium", "High"])
        hrs = round(rng.uniform(0.5, {"High": 12, "Medium": 30, "Low": 60}[pr]), 1)
        res = "Yes" if rng.random() > 0.12 else "No"
        out.append([f"TK-{30001 + i}", t, rng.choice(["Call", "WhatsApp", "Email", "Walk-in"]), cat, pr, hrs if res == "Yes" else None, res,
                    rng.randint(1, 5) if res == "Yes" else None])
    out.sort(key=lambda r: r[1])
    return pd.DataFrame(out, columns=["TicketID", "Opened", "Channel", "Category", "Priority", "HoursToResolve", "Resolved", "CSAT"])


TELCO = _telco()

# ------------------------------------------------------------------------------------------- loans (bank)


def _loans(n=40, seed=141):
    rng = random.Random(seed)
    out = []
    for i in range(n):
        sec = rng.choice(["Trading", "Agriculture", "Transport", "Salary", "Manufacturing"])
        amt = int(round(rng.uniform(0.3, 8) * 1e6, -4))
        tenor = rng.choice([6, 12, 12, 18, 24])
        rate = rng.choice([0.18, 0.21, 0.24, 0.27])
        p_def = {"Trading": 0.12, "Agriculture": 0.2, "Transport": 0.15, "Salary": 0.04, "Manufacturing": 0.08}[sec]
        st = "Default" if rng.random() < p_def else ("Late" if rng.random() < 0.15 else "Current")
        out.append([f"LN-{6001 + i}", rng.choice(["Aba", "Onitsha", "Ikeja", "Kano", "Ibadan"]), sec, amt, tenor, rate, rng.randint(22, 64),
                    rng.choice(["F", "M"]), st])
    return pd.DataFrame(out, columns=["LoanID", "Branch", "Sector", "LoanAmount", "TenorMonths", "InterestRate", "Age", "Gender", "Status"])


LOANS = _loans()

# ------------------------------------------------------------------------------------------- marketing campaigns
CAMP = pd.DataFrame([
    ["Radio Lagos", "Radio", 1200000, 850000, 6800, 410, 2850000], ["Instagram Ads", "Social", 900000, 2400000, 31000, 980, 4100000],
    ["Billboard Ikeja", "Outdoor", 2500000, 1500000, 0, 260, 3300000], ["WhatsApp Blast", "Messaging", 150000, 60000, 5200, 300, 1250000],
    ["Google Search", "Search", 1100000, 420000, 18500, 1210, 5600000], ["TV Spot NTA", "TV", 3800000, 5200000, 0, 520, 6100000],
    ["Influencer Abuja", "Social", 700000, 980000, 14200, 450, 2100000], ["SMS Promo", "Messaging", 250000, 120000, 3100, 190, 640000]],
    columns=["Campaign", "Channel", "Spend", "Impressions", "Clicks", "Leads", "Sales"])

# ------------------------------------------------------------------------------------------- rent listings


def _rent(n=30, seed=151):
    rng = random.Random(seed)
    areas = {"Yaba": (1.6, 8), "Lekki Phase 1": (4.5, 18), "Ikeja GRA": (3.8, 14), "Surulere": (1.4, 9), "Gwarinpa": (2.2, 15),
             "Wuse 2": (4.0, 4), "Old GRA PH": (2.8, 5), "Bodija": (1.2, 6)}
    out = []
    for i in range(n):
        a = rng.choice(list(areas))
        base, km = areas[a]
        beds = rng.choice([1, 2, 2, 3, 3, 4])
        typ = "Mini flat" if beds == 1 else rng.choice(["Flat", "Flat", "Terrace", "Duplex"]) if beds >= 3 else "Flat"
        rent = int(round(base * (0.6 + 0.35 * beds) * (1.25 if typ == "Duplex" else 1) * rng.uniform(0.85, 1.15) * 1e6, -4))
        out.append([f"L{201 + i}", a, typ, beds, rng.choice(["Yes", "No", "No"]), round(km * rng.uniform(0.8, 1.2), 1), rent])
    return pd.DataFrame(out, columns=["ListingID", "Area", "Type", "Bedrooms", "Furnished", "KmToCBD", "AnnualRent"])


RENT = _rent()

# ------------------------------------------------------------------------------------------- football (NPFL-style results)


def _football(seed=161):
    rng = random.Random(seed)
    teams = ["Enyimba", "Rangers", "Kano Pillars", "Rivers United", "Shooting Stars", "Remo Stars", "Plateau United", "Lobi Stars"]
    out = []
    md = 1
    for i in range(0, 24):
        h, a = rng.sample(teams, 2)
        hg, ag = rng.choice([0, 1, 1, 2, 2, 3]), rng.choice([0, 0, 1, 1, 2])
        out.append([md, D(2025, 2, 1) + dt.timedelta(days=7 * (md - 1)), h, a, hg, ag, int(rng.uniform(3000, 22000))])
        if i % 4 == 3:
            md += 1
    return pd.DataFrame(out, columns=["Matchday", "Date", "Home", "Away", "HomeGoals", "AwayGoals", "Attendance"])


FOOTBALL = _football()

# ------------------------------------------------------------------------------------------- fuel price by state


def _fuel(seed=171):
    rng = random.Random(seed)
    out = []
    for st, f in {"Lagos": 1.0, "FCT": 1.03, "Kano": 1.06, "Rivers": 1.02, "Borno": 1.12}.items():
        for i, mo in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun"]):
            out.append([st, mo, int(round(950 * f * (1 + 0.025 * i) * rng.uniform(0.98, 1.02)))])
    return pd.DataFrame(out, columns=["State", "Month", "PricePerLitre"])


FUEL = _fuel()

# ------------------------------------------------------------------------------------------- inventory (SuperMart warehouse)


def _inv(seed=181):
    rng = random.Random(seed)
    out = []
    for r in PRODUCTS.itertuples(index=False):
        daily = rng.randint(2, 30) if r.Category == "Groceries" else rng.randint(1, 9)
        lead = rng.choice([3, 5, 7, 10])
        reorder = daily * lead
        stock = int(reorder * rng.choice([0.4, 0.7, 0.9, 1.3, 1.8, 2.5]))
        out.append([r.ProductID, r.Product, r.Category, stock, daily, lead, reorder, int(r.UnitCost)])
    return pd.DataFrame(out, columns=["ProductID", "Product", "Category", "Stock", "DailySales", "LeadDays", "ReorderLevel", "UnitCost"])


INV = _inv()

# ------------------------------------------------------------------------------------------- government permit office


def _gov(n=30, seed=191):
    rng = random.Random(seed)
    tgt = {"Building permit": 21, "Business permit": 10, "C of O": 60, "Land search": 7}
    out = []
    for i, d in enumerate(_dates(rng, D(2025, 2, 3), D(2025, 4, 30), n)):
        ty = rng.choice(list(tgt))
        office = rng.choice(["Alausa", "Ikorodu", "Epe", "Badagry"])
        days = max(1, int(tgt[ty] * rng.uniform(0.5, 1.6)))
        out.append([f"APP-{8101 + i}", d, office, ty, tgt[ty], days, d + dt.timedelta(days=days), rng.choice(["Online", "Online", "Walk-in"])])
    return pd.DataFrame(out, columns=["AppID", "Submitted", "Office", "Type", "TargetDays", "DaysTaken", "Completed", "Channel"])


GOV = _gov()

# ------------------------------------------------------------------------------------------- mining core samples


def _mine(n=20, seed=201):
    rng = random.Random(seed)
    out = []
    for i in range(n):
        pit = rng.choice(["Pit A (Ilesha)", "Pit B (Ilesha)", "Pit C (Zamfara)"])
        depth = rng.choice([10, 20, 30, 40, 50, 60])
        g = round(max(0.3, rng.gauss({"Pit A (Ilesha)": 2.4, "Pit B (Ilesha)": 1.6, "Pit C (Zamfara)": 3.1}[pit] - depth / 100, 0.5)), 2)
        out.append([f"CS-{301 + i}", pit, f"BH-{rng.randint(1, 6):02d}", depth, g, int(rng.uniform(800, 3500))])
    return pd.DataFrame(out, columns=["SampleID", "Pit", "Borehole", "DepthM", "GoldGperT", "Tonnes"])


MINE = _mine()


if __name__ == "__main__":
    for nm in ["RETAIL", "HOSP", "UNIV", "HOTEL", "STAFF", "MARKET", "DELIV", "MOMO", "RAIN", "MONTHLY", "FARM", "POWER", "TELCO", "LOANS",
               "CAMP", "RENT", "FOOTBALL", "FUEL", "STORES", "PRODUCTS"]:
        df = globals()[nm]
        print(f"{nm:9s} {df.shape}  {list(df.columns)}")
        print(df.head(3).to_string(index=False)[:400])


def mblk(df, by, specs, caption="Summary (information)", total="All", sort=None, **kw):
    """Summary block with several measures per group.
    specs: list of (header, column, agg, fmt) e.g. ("Avg stay", "LOS", "mean", "dec1"); agg in count/sum/mean/max/min/nunique."""
    g = df.groupby(by, sort=True)
    keys = list(g.groups.keys())
    out = [[by] + [s[0] for s in specs]]
    body = []
    for k in keys:
        sub = g.get_group(k)
        body.append([k] + [_agg(sub[c], a, f) for _, c, a, f in specs])
    if sort:
        j = [s[0] for s in specs].index(sort) + 1
        body.sort(key=lambda r: -r[j])
    out += body
    if total:
        out.append([total] + [_agg(df[c], a, f) for _, c, a, f in specs])
    return dict(rows=out, fmts={s[0]: s[3] for s in specs}, caption=caption, **kw)


def _agg(s, a, f):
    v = len(s) if a == "count" else (s.nunique() if a == "nunique" else getattr(s, a)())
    v = float(v)
    nd = {"dec1": 1, "dec2": 2, "pct": 4, "pct0": 4}.get(f, 0)
    return round(v, nd) if nd else int(round(v))
