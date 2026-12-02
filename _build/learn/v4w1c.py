"""Edition 4 · Week 1 · Modules 1.7 - 1.9 (Excel tables, formulas, tidy data).

Progression inside 1.8: formulas with cell references › functions SUM / MAX › operators › references and $ ›
the six essential functions › COUNTIF through Insert Function. Every student formula repeats a tutor example from the
same block with a different row or column. Structured references (tStores25[Sales]) only start in 1.7.6.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import w1_data as W
from v4w1a import naira


def m18(m, k):
    st = W.table("tStores25")
    base = st[["Store_ID", "Store_Name", "Zone", "Sales", "Profit", "Orders", "Target"]].copy()
    I = {n: i for i, n in enumerate(base.Store_Name)}

    m.sec("1.8.1", "What is a Formula?")
    m.say("A formula is a calculation you write in a cell. Every formula starts with an equal sign (=). Excel shows the "
          "result in the cell and works it out again whenever the numbers change. Like a recipe card: write the method once "
          "and it works for any quantity.")
    t = m.range(base, "rStores18", "SuperMart Store Results FY2025 (copy as a plain range)",
                fmts={"Sales": "naira", "Profit": "naira", "Orders": "int", "Target": "naira"},
                label="The data for this whole module: the 12 SuperMart stores as a plain range of cells")
    c = t.cell
    ik, lk = I["Lagos - Ikeja"], I["Lagos - Lekki"]
    m.say(f"In this range, Lagos - Ikeja's Sales is in cell {c(ik, 'Sales')} and its Profit is in {c(ik, 'Profit')}. "
          f"Cost = Sales − Profit.")
    m.steps([f"Click an empty cell to the right of the range, for example K{t.first_row}.",
             f"Type ={base.Sales[ik]}-{base.Profit[ik]} and press Enter. It works, but if the sales figure is corrected the "
             f"answer stays wrong: the number is typed inside the formula.",
             f"Now type ={c(ik, 'Sales')}-{c(ik, 'Profit')} and press Enter. Same answer, but it uses the CELLS, so it "
             f"updates by itself.", "Click the cell and read the Formula Bar: it shows the formula; the cell shows the answer."],
            label="Worked example: the cost of Lagos - Ikeja")
    m.worked([("Cost of Lagos - Ikeja, typed numbers", f"={base.Sales[ik]}-{base.Profit[ik]}",
               base.Sales[ik] - base.Profit[ik], "naira", "Works, but never updates"),
              ("Cost of Lagos - Ikeja, cell references", f"={c(ik, 'Sales')}-{c(ik, 'Profit')}",
               base.Sales[ik] - base.Profit[ik], "naira", "Updates when the cells change"),
              ("Margin of Lagos - Ikeja = Profit ÷ Sales", f"={c(ik, 'Profit')}/{c(ik, 'Sales')}",
               base.Profit[ik] / base.Sales[ik], "pct", "Profit kept from each ₦1 of sales")])
    m.key("Refer to cells, not typed numbers.")
    m.mc("What must every formula start with?", ["A letter", "=", "#", "A space"], "B", "Every formula starts with =.")
    m.num(f"Same steps for Lagos - Lekki: in the answer cell type ={c(lk, 'Sales')}-{c(lk, 'Profit')}. What is the cost?",
          base.Sales[lk] - base.Profit[lk], "Sales minus Profit, using the cells.", fmt="naira",
          formula=f"={c(lk, 'Sales')}-{c(lk, 'Profit')}", data="rStores18")
    jos = I["Jos - Rayfield"]
    m.num(f"Now Jos - Rayfield (row {t.first_row + jos}): type the cost formula yourself, Sales cell minus Profit cell.",
          base.Sales[jos] - base.Profit[jos], f"={c(jos, 'Sales')}-{c(jos, 'Profit')}", fmt="naira",
          formula=f"={c(jos, 'Sales')}-{c(jos, 'Profit')}", data="rStores18")
    m.num(f"Margin of Lagos - Lekki: type ={c(lk, 'Profit')}/{c(lk, 'Sales')} (format the answer as % if you like).",
          base.Profit[lk] / base.Sales[lk], "Profit ÷ Sales. 0.262 and 26.2% are both accepted.", fmt="pct",
          formula=f"={c(lk, 'Profit')}/{c(lk, 'Sales')}", data="rStores18")
    m.tf("A formula with typed numbers updates when the data changes.", False, "Only cell references update.")

    m.sec("1.8.2", "What is a Function?")
    m.say("A function is a ready-made calculation with a name. You give it values (arguments) in brackets: "
          "=NAME(argument). Instead of adding twelve cells one by one (=E2+E3+E4+…), you write =SUM(E2:E13). E2:E13 means "
          "'every cell from E2 down to E13': a range.")
    m.worked([("Total sales of the 12 stores", f"=SUM({t.rng('Sales')})", base.Sales.sum(), "naira", "SUM adds a range"),
              ("Biggest sales", f"=MAX({t.rng('Sales')})", base.Sales.max(), "naira", "MAX finds the largest value")],
             label="Worked example: two functions on the Sales column of the range")
    m.mc(f"In =SUM({t.rng('Sales')}), what is {t.rng('Sales')}?", ["The function name", "The argument (a range of cells)", "An error", "A sheet"],
         "B", "The range inside the brackets is the argument.")
    m.num(f"Same steps on the Profit column: type =SUM({t.rng('Profit')}). What is the total profit?", base.Profit.sum(),
          "SUM of the Profit range.", fmt="naira", formula=f"=SUM({t.rng('Profit')})", data="rStores18")
    m.num(f"Same steps on Orders: type =MAX({t.rng('Orders')}). What is the most orders any store had?", base.Orders.max(),
          "MAX of the Orders range.", formula=f"=MAX({t.rng('Orders')})", data="rStores18")
    m.num(f"Total target of the 12 stores: type =SUM({t.rng('Target')}).", base.Target.sum(), "SUM of the Target range.",
          fmt="naira", formula=f"=SUM({t.rng('Target')})", data="rStores18")

    m.sec("1.8.3", "Difference Between a Formula and a Function")
    m.say("A formula is the whole calculation; a function is one ready-made tool inside it. Every function is used inside a "
          "formula, but not every formula uses a function.")
    m.grid(["", "Formula", "Function"],
           [["What it is", "Any calculation you write", "A ready-made, named calculation"],
            ["Starts with", "= (always)", "Its name, inside a formula"],
            ["Example", f"={c(ik, 'Profit')}/{c(ik, 'Sales')}", f"SUM({t.rng('Sales')})"]], spans=[2, 5, 5])
    m.worked([("Chain margin = total profit ÷ total sales", f"=SUM({t.rng('Profit')})/SUM({t.rng('Sales')})",
               base.Profit.sum() / base.Sales.sum(), "pct", "One formula using two functions")],
             label="Worked example: a formula that contains two functions")
    m.pick(f"={c(ik, 'Sales')}-{c(ik, 'Profit')}: does it use a function?", ["Yes", "No"], "No",
           "It is a formula with no function name in it.")
    m.pick(f"=MAX({t.rng('Sales')}): which part is the function?", ["The = sign", "MAX", t.rng("Sales"), "The brackets"], "MAX", "MAX is the function name.")
    m.num(f"Same steps for the average order value of the chain: type =SUM({t.rng('Sales')})/SUM({t.rng('Orders')}).",
          base.Sales.sum() / base.Orders.sum(), "Total sales ÷ total orders.", fmt="naira",
          formula=f"=SUM({t.rng('Sales')})/SUM({t.rng('Orders')})", data="rStores18")

    m.sec("1.8.4", "The Equal Sign and Formula Structure")
    m.say("Start with =, then the calculation. While you type, Excel colours each cell reference and draws the same colour "
          "around the cells on the sheet: an easy way to check you picked the right cells.")
    m.grid(["Part", "=", "SUM", "(", "E2:E13", ")", "/", "12"],
           [["Meaning", "starts it", "function", "opens", "argument", "closes", "divide", "number"]],
           spans=[2, 1, 2, 1, 2, 1, 1, 2], label="Anatomy of =SUM(E2:E13)/12")
    m.points(["Without =, Excel stores the text 'SUM(E2:E13)', not a result.", "Brackets come in pairs.",
              "Commas separate arguments (some computers use semicolons).", "Press Enter to finish; F2 to edit."], label="Rules")
    m.mc(f"You type SUM({t.rng('Sales')}) without the =. What does Excel show?", ["The total", f"The text SUM({t.rng('Sales')})", "An error",
                                                                     "Zero"], "B", "Without =, it is just text.")
    m.pick("Which key finishes a formula?", ["Enter", "Esc", "F12", "Ctrl+N"], "Enter", "Enter accepts it.")
    m.tf("Brackets in a formula must come in pairs.", True, "Every ( needs a ).")

    m.sec("1.8.5", "Arithmetic Operators and Order of Operations (BODMAS)")
    m.say("Excel does not simply read left to right. It works Brackets first, then powers (Orders), then Division and "
          "Multiplication, then Addition and Subtraction. Use brackets to make the order you want certain.")
    m.grid(["Operator", "Meaning", "Example"],
           [["+  -", "Add, subtract", "=10-4 gives 6"], ["*  /", "Multiply, divide", "=6*2 gives 12"],
            ["^", "Power", "=2^3 gives 8"], ["%", "Percent", "=50000*7.5% gives 3,750"]], spans=[2, 4, 6])
    m.worked([("Multiply first", "=10+20*3", 70, "int", "20×3 = 60, then +10"),
              ("Brackets first", "=(10+20)*3", 90, "int", "10+20 = 30, then ×3"),
              ("Divide first", "=100-20/4", 95, "int", "20÷4 = 5, then 100−5"),
              ("Price plus 7.5% VAT", "=50000*(1+7.5%)", 53750, "int", "Brackets: 1.075, then × 50,000")],
             label="Worked example: BODMAS in action")
    m.num("Type =10+5*2 in the answer cell. What is the result?", 20, "Multiply first: 5×2 = 10, then +10.", formula="=10+5*2")
    m.num("Type =(10+5)*2. What is the result?", 30, "Brackets first: 15, then ×2.", formula="=(10+5)*2")
    m.num("Type =200-50/5. What is the result?", 190, "Divide first: 10, then 200−10.", formula="=200-50/5")
    m.num("Same pattern as the VAT example: type =20000*(1+7.5%). What is the price with VAT?", 21500,
          "1.075 × 20,000.", formula="=20000*(1+7.5%)")
    m.num("Type =3^2. What is the result?", 9, "3 to the power 2 = 3×3.", formula="=3^2")

    m.sec("1.8.6", "Cell References and Reference Types")
    m.say("A cell reference names a cell by its column letter and row number (C4), so a formula uses whatever value is in "
          "that cell now. When you copy a formula, a reference either moves with it (relative) or stays fixed (absolute, "
          "with $ signs).")
    m.grid(["Type", "Written", "When the formula is copied"],
           [["Relative", "E2", "Column and row both move"], ["Absolute", "$E$2", "Never moves: a fixed input such as a VAT rate"],
            ["Mixed", "E$2 or $E2", "Only the part without $ moves"], ["Range", "E2:E13", "A block of cells"],
            ["Other sheet", "'Data_Stores25'!E2", "A cell on another worksheet"]], spans=[2, 4, 6])
    types = ["Relative", "Absolute", "Mixed", "Range", "Other sheet"]
    m.pick("What type of reference is $B$1?", types, "Absolute", "Both parts have $.")
    m.pick(f"What type of reference is {t.rng('Sales')}?", types, "Range", "A block of cells.")
    m.pick("What type of reference is E$2?", types, "Mixed", "Only the row is fixed.")
    m.num(f"Other-sheet reference: type ='Data_Stores25'!E2 in the answer cell. What number appears?", st.Sales[0],
          "It brings Lagos - Ikeja's sales from Data_Stores25.", fmt="naira", formula="=Data_Stores25!E2", data="tStores25")

    m.sec("1.8.7", "Relative, Absolute and Mixed References (F4)")
    m.say("Put a fixed input (like the VAT rate) in its own cell and lock it with $ signs. While the cursor is on a "
          "reference in the formula, press F4 to cycle E2 › $E$2 › E$2 › $E2. An absolute reference is like your home "
          "address on every letter you send: the letters change, the address stays the same.")
    inp = m.s.inputs([("VAT rate", 0.075, "pct", "The fixed input: one cell, used by every row")])
    vat = inp["VAT rate"]
    vat_rel = vat.replace("$", "")
    rows = []
    for i in range(3):
        rows.append((f"VAT on {base.Store_Name[i]} sales", f"={c(i, 'Sales')}*{vat}", base.Sales[i] * 0.075, "naira",
                     "Original" if i == 0 else f"Sales cell moved down; {vat} stayed"))
    m.steps([f"Click an empty cell. Type ={c(0, 'Sales')}*{vat_rel}, then press F4 once: the formula becomes "
             f"={c(0, 'Sales')}*{vat}. Press Enter.", "Copy the cell down two rows (drag the fill handle).",
             f"Click the copies: the Sales cell moved down ({c(1, 'Sales')}, {c(2, 'Sales')}) but {vat} stayed fixed."],
            label="Worked example: VAT on each store's sales, with the rate locked")
    m.worked(rows)
    m.warn(f"Without the $, the copy one row down would point at {vat_rel[0]}{int(vat_rel[1:]) + 1}: an empty cell. The answers "
           f"would be wrong.")
    for nme in ("Port Harcourt - GRA", "Abuja - Wuse"):
        i = I[nme]
        m.num(f"Same steps for {nme}: type ={c(i, 'Sales')}*{vat}. What is the VAT?", base.Sales[i] * 0.075,
              f"Sales cell × the locked rate {vat}.", fmt="naira", formula=f"={c(i, 'Sales')}*{vat}", data="rStores18",
              extra=f"The VAT rate is in cell {vat_rel} (tutor block 1.8.7).")
    m.pick("Which key adds the $ signs to a reference?", ["F2", "F4", "F12", "Ctrl+1"], "F4", "F4 cycles the $ signs.")
    m.mc("Why do we lock the VAT rate cell with $?", ["To colour it", "So it does not move when the formula is copied",
                                                      "To hide it", "To make it bold"], "B", "Absolute references stay fixed.")

    m.sec("1.8.8", "Basic Math Formulas")
    m.say("Most business measures are simple arithmetic on two columns. Write it once for the first store, then copy it.")
    rows = [("Cost = Sales − Profit", f"={c(ik, 'Sales')}-{c(ik, 'Profit')}", base.Sales[ik] - base.Profit[ik], "naira", ""),
            ("Margin = Profit ÷ Sales", f"={c(ik, 'Profit')}/{c(ik, 'Sales')}", base.Profit[ik] / base.Sales[ik], "pct", ""),
            ("Attainment = Sales ÷ Target", f"={c(ik, 'Sales')}/{c(ik, 'Target')}", base.Sales[ik] / base.Target[ik], "pct",
             "Above 100% = target beaten"),
            ("Average order value = Sales ÷ Orders", f"={c(ik, 'Sales')}/{c(ik, 'Orders')}", base.Sales[ik] / base.Orders[ik],
             "naira", "Money per order")]
    m.worked(rows, label="Worked example: four measures for Lagos - Ikeja")
    m.warn("Margin and attainment are ratios: format them as %, and never add percentages across stores.")
    for nme, what, a, b, fmt in [("Lagos - Lekki", "attainment", "Sales", "Target", "pct"),
                                 ("Jos - Rayfield", "average order value", "Sales", "Orders", "naira"),
                                 ("Port Harcourt - GRA", "margin", "Profit", "Sales", "pct"),
                                 ("Uyo - Ewet", "attainment", "Sales", "Target", "pct")]:
        i = I[nme]
        m.num(f"Same steps: the {what} of {nme} = {a} ÷ {b}. Type ={c(i, a)}/{c(i, b)}.", base[a][i] / base[b][i],
              f"{a} ÷ {b} for row {t.first_row + i}.", fmt=fmt, formula=f"={c(i, a)}/{c(i, b)}", data="rStores18")
    ow = I["Owerri - New Owerri"]
    m.yn(f"Did Owerri - New Owerri beat its target? (Is Sales ÷ Target above 100%? Use the same formula.)",
         "Yes" if base.Sales[ow] / base.Target[ow] >= 1 else "No", f"={c(ow, 'Sales')}/{c(ow, 'Target')} gives "
         f"{base.Sales[ow] / base.Target[ow]:.1%}.", data="rStores18")

    m.sec("1.8.9", "Core Built-in Functions")
    m.say("Excel has over 450 functions, grouped by category on the Formulas tab. A small core covers most analyst work; "
          "later weeks add more.")
    m.grid(["Category", "Core functions", "What they do"],
           [["Math", "SUM, ROUND", "Add up; round"], ["Statistical", "AVERAGE, COUNT, COUNTA, MAX, MIN, COUNTIF",
                                                     "Averages, counts, biggest and smallest"],
            ["Text", "LEFT, UPPER, PROPER, TRIM", "Work with words (Week 2)"], ["Date", "TODAY, YEAR, MONTH", "Work with dates (Week 2)"],
            ["Logical", "IF, AND, OR", "Make decisions (Week 2)"], ["Lookup", "XLOOKUP", "Bring in data from another table (Week 2)"]],
           spans=[2, 5, 5])
    m.steps(["Click the Formulas tab.", "Look at the Function Library group: Math & Trig, Statistical, Text, Date & Time, "
             "Logical, Lookup & Reference.", "Click Math & Trig and scroll to SUM: hover to read what it does."],
            label="Find the categories on the ribbon")
    cats = ["Math", "Statistical", "Text", "Date", "Logical", "Lookup"]
    m.pick("Which category is AVERAGE in?", cats, "Statistical", "Averages and counts are statistical.")
    m.pick("Which category is PROPER in?", cats, "Text", "PROPER changes text.")
    m.pick("Which category is SUM in?", cats, "Math", "SUM is a math function.")
    m.pick("Which tab holds the Function Library?", ["Home", "Insert", "Formulas", "Data"], "Formulas", "Formulas tab.")

    m.sec("1.8.10", "Using Insert Function (fx)")
    m.say("If you do not know a function's name or arguments, let Excel guide you. The fx button (left of the Formula Bar) "
          "opens a searchable list and a form for the arguments. COUNTIF counts the cells that meet a condition.")
    loss = int((base.Profit < 0).sum())
    m.steps(["Click an empty cell for the result.", "Click fx beside the Formula Bar (or press Shift+F3).",
             "In 'Search for a function' type count cells that meet a condition › Go › pick COUNTIF › OK.",
             f"Range: select the Profit cells {t.rng('Profit')}. Criteria: type <0",
             f"Read the preview (= {loss}) at the bottom of the form, then click OK."],
            label="Worked example: count the loss-making stores with COUNTIF, using fx")
    m.worked([("Stores with Profit below 0", f'=COUNTIF({t.rng("Profit")},"<0")', loss, "int", "The 5 loss-making stores")])
    m.num(f"Same steps with fx: count the stores with Orders above 150. Range = {t.rng('Orders')}, Criteria = >150.",
          int((base.Orders > 150).sum()), f'=COUNTIF({t.rng("Orders")},">150")',
          formula=f'=COUNTIF({t.rng("Orders")},">150")', data="rStores18")
    m.num(f"Same steps: count the stores in the South-West zone. Range = {t.rng('Zone')}, Criteria = South-West.",
          int((base.Zone == "South-West").sum()), f'=COUNTIF({t.rng("Zone")},"South-West")',
          formula=f'=COUNTIF({t.rng("Zone")},"South-West")', data="rStores18")
    m.pick("Which keys open Insert Function?", ["Shift+F3", "F4", "Ctrl+1", "Alt+="], "Shift+F3", "Shift+F3 = Insert Function.")

    m.sec("1.8.11", "AutoSum and the Six Essential Functions")
    m.say("AutoSum (Alt+=) writes a SUM for the numbers above. Its drop-down arrow (Home › Editing › AutoSum ▼) gives the "
          "other everyday functions: Average, Count Numbers, Max and Min.")
    rs = t.rng("Sales")
    m.worked([("Total", f"=SUM({rs})", base.Sales.sum(), "naira", "Adds"),
              ("Average per store", f"=AVERAGE({rs})", base.Sales.mean(), "naira", "Total ÷ how many"),
              ("How many numbers", f"=COUNT({rs})", 12, "int", "Counts numbers only"),
              ("How many filled cells", f"=COUNTA({t.rng('Store_Name')})", 12, "int", "Counts text too"),
              ("Largest", f"=MAX({rs})", base.Sales.max(), "naira", "Lagos - Ikeja"),
              ("Smallest", f"=MIN({rs})", base.Sales.min(), "naira", "Owerri - New Owerri")],
             label="Worked example: the six essentials on the Sales column")
    m.warn("COUNT ignores text. If COUNT is lower than COUNTA on a number column, some numbers are stored as text.")
    m.num(f"Same steps on Profit: =AVERAGE({t.rng('Profit')}). What is the average profit per store?", base.Profit.mean(),
          "AVERAGE of the Profit range.", fmt="naira", formula=f"=AVERAGE({t.rng('Profit')})", data="rStores18")
    m.num(f"=MIN({t.rng('Profit')}): what is the biggest loss (the smallest profit)?", base.Profit.min(),
          "MIN of the Profit range (a negative number).", fmt="naira", formula=f"=MIN({t.rng('Profit')})", data="rStores18")
    m.num(f"=AVERAGE({t.rng('Orders')}): average orders per store? (one decimal is fine)", base.Orders.mean(),
          "AVERAGE of the Orders range.", fmt="dec1", formula=f"=AVERAGE({t.rng('Orders')})", data="rStores18")
    m.num(f"=COUNTA({t.rng('Zone')}): how many filled cells are in the Zone column?", 12, "COUNTA counts text cells too.",
          formula=f"=COUNTA({t.rng('Zone')})", data="rStores18")
    m.pick("Which keys insert AutoSum?", ["Alt+=", "Ctrl+=", "Shift+F3", "F4"], "Alt+=", "Alt + equals.")

    m.sec("1.8.12", "Understanding Formula Errors")
    m.say("An error value tells you what went wrong. Read it before you change anything.")
    m.grid(["Error", "Meaning", "Usual fix"],
           [["#DIV/0!", "Dividing by zero or by an empty cell", "Check the cell you divide by"],
            ["#N/A", "A lookup found no match", "Check spelling and extra spaces (Week 2)"],
            ["#NAME?", "Excel does not know the function name", "Fix the spelling: =SUMM › =SUM"],
            ["#VALUE!", "Wrong type, e.g. text in a sum with +", "Convert text-numbers to numbers"],
            ["#REF!", "The formula points at a deleted cell", "Undo, or rewrite the reference"],
            ["####", "Column too narrow (not an error)", "Widen the column"]], spans=[2, 5, 5])
    m.steps(["Click an empty cell and type =10/0, Enter: #DIV/0!.", "Type =SUMM(1,2), Enter: #NAME? (no such function).",
             "Press Ctrl+Z to undo both."], label="See two errors on purpose")
    errs = ["#DIV/0!", "#N/A", "#NAME?", "#VALUE!"]
    m.mc("You type =SUMM(E2:E13). Which error appears?", errs, "C", "SUMM is not a function name: #NAME?.")
    m.mc("You divide by an empty cell. Which error appears?", errs, "A", "Dividing by zero or blank gives #DIV/0!.")
    m.mc("A cell shows ####. What should you do?", ["Delete the formula", "Widen the column", "Restart Excel", "Nothing can help"],
         "B", "#### only means the column is too narrow.")

    m.sec("1.8.13", "Copying and Extending Formulas Across Data")
    m.say("Write the formula once in the first row, then copy it down. Relative references move for each row; $ references "
          "stay fixed.")
    m.grid(["Method", "How"],
           [["Double-click the fill handle", "Fills down to the last row next to the data"], ["Drag the fill handle", "Fills as far as you drag"],
            ["Ctrl+D", "Fill down from the first cell of a selection"],
            ["Excel table", "Type once: the whole column fills by itself (Module 1.7)"]], spans=[4, 8])
    cc = chr(ord(t.colletter("Target")) + 1)
    m.steps([f"Click {cc}{t.header_row} (the first empty column next to the range) and type the header Cost.",
             f"In {cc}{t.first_row} type ={c(0, 'Sales')}-{c(0, 'Profit')} and press Enter.",
             f"Click {cc}{t.first_row} again and double-click its fill handle: the formula fills down to row {t.last_row}.",
             f"Click {cc}{t.first_row + 5}: the Formula Bar shows ={c(5, 'Sales')}-{c(5, 'Profit')}. The row numbers moved."],
            label=f"Worked example: add a Cost column ({cc}) next to the range and fill it down")
    m.points(["Click a few cells down and read the Formula Bar.", "Check that fixed inputs stayed fixed ($).",
              "Check the last row: did the fill reach the end?"], label="After copying, check")
    m.do([(f"Add the Cost column in column {cc} as in the worked example.", f"{cc}{t.first_row}:{cc}{t.last_row} are filled.")],
         data="rStores18")
    m.num(f"After filling, what Cost does Owerri - New Owerri show in {cc}{t.first_row + ow}?",
          base.Sales[ow] - base.Profit[ow], f"={c(ow, 'Sales')}-{c(ow, 'Profit')}", fmt="naira",
          formula=f"={c(ow, 'Sales')}-{c(ow, 'Profit')}", data="rStores18")
    m.mc(f"Click {cc}{t.first_row + 3}. Which formula does the Formula Bar show?",
         [f"={c(0, 'Sales')}-{c(0, 'Profit')}", f"={c(3, 'Sales')}-{c(3, 'Profit')}", f"={c(3, 'Sales')}-{c(0, 'Profit')}",
          f"={c(0, 'Sales')}-{c(3, 'Profit')}"], "B", "Both references moved down to that row (relative references).",
         data="rStores18")

    m.sec("1.8.14", "Practical Multi-Sector Calculations")
    m.say("The same few patterns (a total, an average, a rate) answer questions in every sector. Here we use the big "
          "Kingsway student list on its own sheet, with other-sheet references (block 1.8.6).")
    stu = W.table("tStudents")
    n = len(stu)
    last = n + 1
    rate = (stu.At_Risk == "Yes").mean()
    m.worked([("Students in the list", f"=COUNTA(Data_Students!A2:A{last})", n, "int", "One row per student"),
              ("Students at risk", f'=COUNTIF(Data_Students!J2:J{last},"Yes")', int((stu.At_Risk == "Yes").sum()), "int", ""),
              ("At-risk rate", f'=COUNTIF(Data_Students!J2:J{last},"Yes")/COUNTA(Data_Students!A2:A{last})', rate, "pct",
               "Rate = how many with the condition ÷ how many in total"),
              ("Average final score", f"=AVERAGE(Data_Students!H2:H{last})", stu.Final_Score.mean(), "dec1", "")],
             label="Worked example: university rates from Data_Students (column J = At_Risk, column H = Final_Score)")
    m.grid(["Sector", "Measure", "Pattern"],
           [["Retail", "Margin", "SUM(Profit) ÷ SUM(Sales)"], ["University", "At-risk rate", "COUNTIF(At_Risk,\"Yes\") ÷ COUNTA(IDs)"],
            ["Hospital", "Average length of stay", "AVERAGE(LOS_Days)"],
            ["Hotel", "Cancellation rate", "COUNTIF(Status,\"Cancelled\") ÷ COUNTA(IDs)"]], spans=[3, 4, 5],
           label="One pattern, many sectors")
    fem = (stu.Gender == "Female").mean()
    m.num(f'Same rate pattern: share of female students = COUNTIF of column E (Gender) for "Female" ÷ COUNTA of column A. '
          f'Type =COUNTIF(Data_Students!E2:E{last},"Female")/COUNTA(Data_Students!A2:A{last}).', fem,
          "Same steps as the at-risk rate, with column E and the word Female.", fmt="pct",
          formula=f'=COUNTIF(Data_Students!E2:E{last},"Female")/COUNTA(Data_Students!A2:A{last})', data="tStudents")
    m.num(f"Same AVERAGE pattern on column G (Study_Hours_Wk): =AVERAGE(Data_Students!G2:G{last}). One decimal is fine.",
          stu.Study_Hours_Wk.mean(), "AVERAGE of column G.", fmt="dec1", formula=f"=AVERAGE(Data_Students!G2:G{last})",
          data="tStudents")
    m.mc("A rate is worked out as ...", ["how many with the condition ÷ how many in total", "total ÷ 100", "MAX − MIN",
                                         "SUM × COUNT"], "A", "Rate = part ÷ whole.")


def m17(m, k):
    st = W.table("tStores25")
    base = st[["Store_ID", "Store_Name", "Zone", "Sales", "Profit", "Orders", "Target"]].copy()
    stu = W.table("tStudents")
    sales = W.table("tSales")

    m.sec("1.7.1", "What is a Dataset?")
    m.say("A dataset is all the data about one subject in one place, arranged as a table: one row per record, one column "
          "per detail. A class register is a dataset: one line per pupil, one column per detail (name, age, attendance).")
    m.grid(["Dataset (table)", "Records", "One row is…", "Sheet in this workbook"],
           [["SuperMart sales (tSales)", f"{len(sales):,}", "one product line on an order", "Data_Sales"],
            ["Kingsway students (tStudents)", f"{len(stu):,}", "one student", "Data_Students"],
            ["SuperMart stores FY2025 (tStores25)", "12", "one store", "Data_Stores25"],
            ["Raw store export (tDirtySales)", "3,387", "one raw line (untidy)", "Data_DirtySales"]], spans=[4, 2, 3, 3])
    m.short("In tStudents, one row is one ...", "student", "Each row describes one student.", data="tStudents",
            alts=("Student", "one student"))
    m.pick("In tSales, one row is one ...", ["store", "product line on an order", "year", "customer"],
           "product line on an order", "Each row is one product on one order.", data="tSales")
    m.mc("Which is a dataset?", ["A class register with one line per pupil", "A single number", "A chart title", "A file name"],
         "A", "A register is a table of records.")

    m.sec("1.7.2", "Rows as Records, Columns as Variables")
    m.say("Read ACROSS a row and you learn everything about one record. Read DOWN a column and you see one detail (a "
          "variable) for every record.")
    m.grid(["Excel", "Statistics", "Databases"], [["Row", "Observation", "Record"], ["Column", "Variable", "Field"],
                                                  ["Header", "Variable name", "Field name"]], spans=[4, 4, 4],
           label="Words that mean the same thing")
    m.steps(["Click the tab Data_Sales. Click A1.", "Press Ctrl+Right Arrow: you reach the last column (K, Profit). 11 columns = "
             "11 variables.", f"Press Ctrl+Down Arrow: you reach the last row ({len(sales) + 1}). {len(sales):,} rows = "
             f"{len(sales):,} records."], label="Worked example: count records and variables in tSales")
    m.num("Same steps on Data_Students: how many variables (columns) does tStudents have?", stu.shape[1],
          "Ctrl+Right from A1 reaches column J: 10 columns.", data="tStudents")
    m.num("How many records (rows under the header) does tStudents have?", len(stu),
          f"Ctrl+Down reaches row {len(stu) + 1}; minus the header row.", data="tStudents")
    m.pick("Another word for a column is ...", ["Record", "Variable", "Observation"], "Variable", "Column = variable = field.")

    m.sec("1.7.3", "Normal Range vs Excel Table")
    m.say("A range is any block of cells, like the store range below. An Excel table is a range that Excel manages as ONE "
          "dataset: it has a name, built-in filters and style, and it grows with new rows.")
    r17 = m.range(base, "rStores17", "SuperMart Store Results FY2025 (copy as a plain range)",
                  fmts={"Sales": "naira", "Profit": "naira", "Orders": "int", "Target": "naira"},
                  label="The 12 SuperMart stores as a plain range of cells: block 1.7.4 turns it into a table")
    r17_addr = f"{r17.cell(0, 'Store_ID')[0]}{r17.header_row}:{r17.cell(0, 'Target')[0]}{r17.last_row}"
    m.grid(["", "Normal range", "Excel table"],
           [["Name", "A1:K9995", "tSales"], ["New rows", "Formulas and charts miss them", "Included automatically"],
            ["Formulas", "Copied down by hand", "Fill the column by themselves"], ["Filters and style", "Added by hand", "Built in"],
            ["References", "=SUM(H2:H9995)", "=SUM(tSales[Sales])"]], spans=[2, 5, 5])
    m.mc("What happens to new rows added under an Excel table?", ["They are ignored", "The table includes them automatically",
                                                                  "They are deleted", "They turn red"], "B",
         "Tables grow with the data.")
    m.pick(f"The store range above ({r17_addr}) is a ...", ["Normal range", "Excel table"], "Normal range",
           "It has no table name.", data="rStores17")
    m.pick("Data_Stores25 holds tStores25, which is a ...", ["Normal range", "Excel table"], "Excel table",
           "It has a name and filter arrows.", data="tStores25")

    m.sec("1.7.4", "Converting a Range to a Table with Ctrl+T")
    m.say("Click one cell inside the data and press Ctrl+T. Excel selects the whole block, as long as there are no blank "
          "rows or columns. Then give the table a name in Table Design › Table Name.")
    m.steps([f"Click any cell inside the store range in block 1.7.3 ({r17_addr}).",
             "Press Ctrl+T. Check the range Excel proposes covers all 13 rows and 7 columns.",
             "Keep 'My table has headers' ticked › OK.", "Table Design › Table Name: type tStores17 and press Enter."],
            label="Worked example: turn the store range into a table")
    m.points(["Exactly one header row", "No blank rows or columns", "No merged cells", "One record per row"],
             label="Before you press Ctrl+T")
    m.warn("If Excel's proposed range stops early, there is a blank row or column. Delete it and try again.")
    m.do([(f"Do the worked example: convert the store range in block 1.7.3 ({r17_addr}) into a table named tStores17.",
           "Banded rows and filter arrows appear; Table Design shows the name tStores17.")], data="rStores17")
    m.pick("Which keys create a table?", ["Ctrl+T", "Ctrl+E", "Ctrl+1", "Ctrl+H"], "Ctrl+T", "T for Table.")
    m.mc("Where do you rename a table?", ["Home › Font", "Table Design › Table Name", "File › Info", "Data › Sort"], "B",
         "Table Design › Table Name.")

    m.sec("1.7.5", "Creating and Formatting Excel Tables")
    m.say("A new table gets a style at once. Table Design lets you change the style and switch parts on or off.")
    m.grid(["Option (Table Design)", "Effect"],
           [["Header Row", "Show or hide the header"], ["Banded Rows", "Alternate row shading"],
            ["Total Row", "Adds a totals row (block 1.7.11)"], ["Filter Button", "Show or hide the arrows"]], spans=[4, 8])
    m.do([("Click inside tStores17, Table Design › Table Styles: pick a light style.", "The colours change; the data does not."),
          ("Untick Banded Rows, then tick it again.", "The stripes disappear, then return.")])
    m.tf("Changing the table style changes the numbers.", False, "Style only changes the look.")

    m.sec("1.7.6", "Table Headers and Structured References")
    m.say("A structured reference names a table column instead of cell addresses: tStores25[Sales] means the whole Sales "
          "column of tStores25. Names are easier to read than addresses, and they grow with the table. Type =SUM(tSt and "
          "Excel offers the table name: press Tab, then [ to pick a column.")
    att_ok = int((st.Attainment >= 1).sum())
    m.worked([("Total sales", "=SUM(tStores25[Sales])", st.Sales.sum(), "naira", "Whole column, by name"),
              ("Stores at or above target", '=COUNTIF(tStores25[Attainment],">=1")', att_ok, "int", "Attainment ≥ 100%"),
              ("Largest profit", "=MAX(tStores25[Profit])", st.Profit.max(), "naira", ""),
              ("Average margin", "=AVERAGE(tStores25[Margin])", st.Margin.mean(), "pct", "AVERAGE: the mean of the column")],
             label="Worked example: structured references on tStores25 (sheet Data_Stores25)")
    m.num("Same steps on Profit: type =SUM(tStores25[Profit]).", st.Profit.sum(), "SUM of the Profit column by name.",
          fmt="naira", formula="=SUM(tStores25[Profit])", data="tStores25")
    m.num('Same COUNTIF steps: count the stores with Margin of 20% or more: =COUNTIF(tStores25[Margin],">=0.2").',
          int((st.Margin >= 0.2).sum()), "COUNTIF on the Margin column.", formula='=COUNTIF(tStores25[Margin],">=0.2")',
          data="tStores25")
    m.num("Average final score of all students: =AVERAGE(tStudents[Final_Score]). One decimal is fine.",
          stu.Final_Score.mean(), "AVERAGE on a column name, as in the worked example.", fmt="dec1",
          formula="=AVERAGE(tStudents[Final_Score])", data="tStudents")
    m.tf("A structured reference grows when new rows are added to the table.", True, "That is one of its benefits.")

    m.sec("1.7.7", "Sorting Data")
    m.say("Sorting puts whole rows in a new order by one or more columns. In a table every column moves together, so each "
          "record stays in one piece.")
    srt = st.sort_values("Sales", ascending=False).reset_index(drop=True)
    m.steps(["Go to Data_Stores25. Click the arrow on the Sales header.", "Choose Sort Largest to Smallest.",
             f"Row 2 is now {srt.Store_Name[0]} and row 3 is {srt.Store_Name[1]}.",
             "To put the rows back: click the Store_ID arrow › Sort A to Z."], label="Worked example: sort the stores by Sales")
    m.steps(["Data › Sort (Alt, A, S, S).", "Sort by Zone, A to Z.", "Add Level › Then by Sales, Largest to Smallest › OK."],
            label="Several levels: Zone, then Sales")
    m.warn("In a plain range, sorting one selected column alone scrambles the records. Always sort the whole table.")
    srtp = st.sort_values("Profit", ascending=False).reset_index(drop=True)
    m.short("Same steps on Profit (Largest to Smallest): which store is now in row 2 (the top)?", srtp.Store_Name[0],
            "The highest profit comes first.", data="tStores25", hint="Afterwards sort Store_ID A to Z to restore the order.")
    m.short("Still sorted by Profit: which store is in the LAST row (row 13)?", srtp.Store_Name[11],
            "The biggest loss comes last.", data="tStores25")
    srto = st.sort_values("Orders").reset_index(drop=True)
    m.short("Sort Orders Smallest to Largest: which store is first?", srto.Store_Name[0], "Fewest orders first.",
            data="tStores25")
    m.pick("Sorting A to Z on a text column puts which first?", ["Abuja - Garki", "Uyo - Ewet"], "Abuja - Garki",
           "Alphabetical order.")

    m.sec("1.7.8", "Filtering Data")
    m.say("A filter hides the rows you do not need, without deleting them. Each column's arrow offers text, number or date "
          "filters. The status bar then says how many records are showing.")
    m.steps(["Go to Data_Stores25. Click the Profit arrow › Number Filters › Less Than.", "Type 0 › OK.",
             f"Only {int((st.Profit < 0).sum())} stores show. The status bar says '{int((st.Profit < 0).sum())} of 12 records found'.",
             "To clear: click the Profit arrow › Clear Filter From 'Profit'."], label="Worked example: show only the loss-making stores")
    m.warn("SUM still counts hidden rows. Use the table's Total Row (block 1.7.11) to total only the visible rows.")
    m.num("Same steps on Zone: filter Zone = South-South. How many stores show?", int((st.Zone == "South-South").sum()),
          "Zone arrow › untick (Select All) › tick South-South.", data="tStores25")
    m.num("Filter Attainment › Number Filters › Greater Than Or Equal To › 1. How many stores show?", att_ok,
          "Stores at or above target.", data="tStores25")
    n_eng = int((stu.Faculty == "Engineering").sum())
    m.num("On Data_Students filter Faculty = Engineering. How many records does the status bar say are found?", n_eng,
          "Read 'N of 5840 records found'.", data="tStudents")
    m.tf("Filtering deletes the hidden rows.", False, "Filters only hide rows.")

    m.sec("1.7.9", "Removing Duplicates")
    m.say("Duplicate records make counts and totals too big. Remove Duplicates deletes rows that repeat an earlier row in "
          "the columns you choose. Copy the sheet first: you cannot undo it after saving.")
    dup = pd.DataFrame({"Row_ID": [7065, 9139, 8743, 9139, 6914, 9655, 7065, 7193, 9655, 8613],
                        "Store_Name": ["Abuja - Wuse", "Abuja - Wuse", "Ibadan - Ring Road", "Abuja - Wuse", "Lagos - Ikeja",
                                       "Lagos - Lekki", "Abuja - Wuse", "Enugu - Independence Layout", "Lagos - Lekki",
                                       "Abuja - Wuse"],
                        "Sales": [27816, 52752, 14352, 52752, 215968, 9296, 27816, 218352, 9296, 114848]})
    t = m.table(dup, "tDup17", "Practice Duplicates Table (10 SuperMart lines, some repeated)", fmts={"Sales": "naira"},
                label="Practice table: some Row_IDs appear twice")
    m.steps(["Click inside tDup17.", "Data › Remove Duplicates.", "Untick everything except Row_ID (a Row_ID should appear only "
             "once) › OK.", f"Excel reports: '{len(dup) - dup.Row_ID.nunique()} duplicate values found and removed; "
             f"{dup.Row_ID.nunique()} unique values remain'."], label="Worked example: remove repeated Row_IDs")
    m.warn("Choosing too few columns (for example only Store_Name) deletes real records. Decide what makes a row unique first.")
    m.num("Before removing anything, count: how many Row_IDs in tDup17 appear twice?", int(dup.Row_ID.duplicated().sum()),
          "7065, 9139 and 9655 each appear twice.", data="tDup17")
    m.num("If you (wrongly) remove duplicates on Store_Name only, how many rows would remain?", dup.Store_Name.nunique(),
          "One row per distinct store name: real lines are lost.", data="tDup17")
    m.mc("What should you do BEFORE Remove Duplicates?", ["Delete the header", "Copy the sheet", "Merge cells", "Print"], "B",
         "Keep a copy: it cannot be undone after saving.")

    m.sec("1.7.10", "Auto-Expansion and Calculated Columns")
    m.say("A calculated column is a table column whose formula, typed once, fills every row by itself and continues into "
          "new rows. In a table formula, [@Profit] means 'the Profit of THIS row'.")
    calc = st[["Store_Name", "Sales", "Profit", "Orders", "Target"]].copy()
    t = m.table(calc, "tCalc17", "SuperMart Store Results FY2025 (practice copy for calculated columns)",
                fmts={"Sales": "naira", "Profit": "naira", "Orders": "int", "Target": "naira"},
                label="Practice table: add new columns to the right of this table")
    nxt = chr(ord(t.colletter("Target")) + 1)
    m.steps([f"Click {nxt}{t.header_row} (the first empty cell right of the header) and type Cost. The table grows to "
             f"include it.", f"In {nxt}{t.first_row} type =[@Sales]-[@Profit] and press Enter.",
             "Every row fills at once: that is a calculated column."], label="Worked example: add a Cost column")
    m.worked([("Cost of the first store (Lagos - Ikeja)", f"={t.cell(0, 'Sales')}-{t.cell(0, 'Profit')}",
               calc.Sales[0] - calc.Profit[0], "naira", "What the new column shows in its first row")])
    nx2 = chr(ord(nxt) + 1)
    jos = int(calc.index[calc.Store_Name == "Jos - Rayfield"][0])
    m.do([(f"Same steps: add a column AOV in {nx2} with =[@Sales]/[@Orders].", "Every row fills with sales per order.")],
         data="tCalc17")
    m.num(f"What AOV does your new column show for Jos - Rayfield?", calc.Sales[jos] / calc.Orders[jos],
          "Sales ÷ Orders for that row.", fmt="naira", formula=f"={t.cell(jos, 'Sales')}/{t.cell(jos, 'Orders')}",
          data="tCalc17")
    m.tf("A calculated column must be copied down by hand.", False, "It fills itself.")

    m.sec("1.7.11", "Table Design, Total Row and Naming Tables")
    m.say("Give every table a meaningful name, and use the Total Row for quick totals that respect filters. The Total Row "
          "writes SUBTOTAL formulas, which ignore rows hidden by a filter.")
    m.grid(["Choose in the Total Row", "Excel writes"],
           [["Sum", "=SUBTOTAL(109,[Sales])"], ["Average", "=SUBTOTAL(101,[Sales])"], ["Count", "=SUBTOTAL(103,[Store_Name])"]],
           spans=[5, 7])
    m.steps(["Click inside tCalc17. Table Design › tick Total Row (or Ctrl+Shift+T).", "A Total row appears under the table.",
             "Click the Total cell under Sales › arrow › Sum.", "Filter Store_Name to show only the two Lagos stores: the "
             f"total changes to {naira(calc.Sales[:2].sum())}. Clear the filter afterwards."],
            label="Worked example: a Total Row that follows the filter")
    m.points(["Start with t, then a clear noun: tSales, tStores25", "No spaces; letters, numbers and _ only",
              "Rename in Table Design › Table Name", "See all names: Formulas › Name Manager (Ctrl+F3)"], label="Naming tables")
    m.num("Same steps: in the Total Row of tCalc17 choose Sum under Profit (no filter). What does it show?", calc.Profit.sum(),
          "SUBTOTAL(109) of Profit.", fmt="naira", data="tCalc17")
    m.num("Filter tCalc17 to the two Abuja stores. What does the Sales total show now?",
          calc.Sales[calc.Store_Name.str.startswith("Abuja")].sum(), "Only visible rows are added.", fmt="naira",
          data="tCalc17")
    m.mc("Which table name follows the standard?", ["Table1", "my data", "tSales", "Sales Table 2025!"], "C",
         "t + a clear noun, no spaces.")

    m.sec("1.7.12", "Why Excel Tables Are Better Than Normal Ranges")
    m.say("Tables remove a whole class of mistakes: missed rows, formulas not copied, hard-to-read references.")
    m.grid(["Benefit", "What it prevents"],
           [["Grows automatically", "New rows missed by formulas and charts"], ["Calculated columns", "Formulas copied to only some rows"],
            ["Structured references", "Unreadable formulas such as =SUM(H2:H9995)"],
            ["Built-in sort and filter", "Sorting one column and scrambling records"],
            ["Total Row with SUBTOTAL", "Totals that include hidden rows"],
            ["A named object", "Confusion about which data a report uses"]], spans=[4, 8])
    m.mc("Which mistake does a calculated column prevent?", ["Wrong colours", "Formulas copied to only some rows",
                                                             "Slow computers", "Typing errors in names"], "B",
         "The formula fills every row.")
    m.yn("Should you turn every dataset into an Excel table before analysing it?", "Yes",
         "Tables prevent many mistakes and are what Power Query and PivotTables use.")


def m19(m, k):
    dirty = W.table("tDirtySales")
    laws = ["Law 1", "Law 2", "Law 3", "Law 4", "Law 5", "Law 6", "Law 7", "Law 8", "Law 9", "Law 10", "Law 11", "Law 12"]

    m.sec("1.9.1", "The Tidy Data Foundation")
    m.say("Tidy data has one shape: each variable is a column, each record is a row, each cell holds one value. Tables, "
          "PivotTables, Power Query and Power BI all expect it. Like a well-packed shop shelf: one product per slot, every "
          "slot labelled.")
    m.grid(["Laws 1-6", "Laws 7-12"],
           [["1  One record per row", "7  Blank and zero mean different things"],
            ["2  One variable per column", "8  Keep raw data separate from reports"],
            ["3  One value per cell", "9  Control your vocabulary"], ["4  One header row", "10  Store calculations, not typed results"],
            ["5  No spacer rows or blank columns", "11  No merged cells"], ["6  ISO dates (yyyy-mm-dd)", "12  Document everything"]],
           spans=[6, 6], bold_first=False, label="The twelve laws")
    m.say("Throughout this module we inspect the raw store export tDirtySales (sheet Data_DirtySales) and find where it "
          "breaks the laws. Work on your Practice_Dirty copy from block 1.5.16 when you change anything.")
    m.num("How many tidy data laws are there?", 12, "Twelve laws.")
    m.mc("In tidy data, each column is ...", ["one record", "one variable", "one file", "one chart"], "B", "Columns = variables.")
    m.tf("Tidy data is only needed for Power BI.", False, "Every tool expects it.")

    m.sec("1.9.2", "Law 1: One Record per Row")
    m.say("Each row describes exactly one record, and every record appears exactly once. Duplicate rows and subtotal rows "
          "break counts and totals, because every row is counted as one record.")
    m.grid(["Breach", "Example", "Fix"],
           [["Duplicate row", "Row_ID 6748 twice in tDirtySales (60 repeats)", "Remove Duplicates (block 1.7.9)"],
            ["Subtotal row inside data", "'Lagos total' typed between sales lines", "Delete it; total in a report"],
            ["Two records in one row", "Two products typed in one order line", "One row per product"]], spans=[3, 5, 4])
    m.steps(["On Data_DirtySales, click the Row_ID arrow › Sort Smallest to Largest (on your copy).",
             "Type 6748 in the arrow's search box: two rows appear. That is a duplicate record."],
            label="Worked example: see a duplicate")
    m.pick("A row that says 'Lagos total' in the middle of sales lines breaks which law?", laws[:6], "Law 1",
           "A subtotal row is not a record.")
    m.num("How many repeated records does tDirtySales have? (See the breach table.)", 60, "60 repeats.",
          extra="Data: the grid in tutor block 1.9.2 above.")
    m.yn("Same steps as the worked example with Row_ID 6748: on Practice_Dirty, filter Row_ID and search 6748. Do two rows "
         "appear?", "Yes", "It is one of the duplicates.", data="tDirtySales", hint="Use your copy Practice_Dirty.")

    m.sec("1.9.3", "Law 2: One Variable per Column")
    m.say("Each column holds one variable, in one form. Months or quarters spread across columns (Jan, Feb, Mar…) is the "
          "most common breach: it looks like a report but cannot be filtered or summed easily.")
    m.grid(["Store", "Q1", "Q2", "→", "Store", "Quarter", "Sales"],
           [["Lagos - Ikeja", "₦…", "₦…", "", "Lagos - Ikeja", "Q1", "₦…"], ["Lagos - Lekki", "₦…", "₦…", "", "Lagos - Ikeja", "Q2", "₦…"],
            ["", "", "", "", "Lagos - Lekki", "Q1", "₦…"]], spans=[2, 1, 1, 1, 3, 2, 2],
           label="Wide (untidy) on the left, long (tidy) on the right. The fix (unpivot) is taught in Week 2.")
    disc_pct = int(sum(isinstance(v, str) and v.endswith("%") for v in dirty.Discount))
    m.warn(f"A Discount column mixing 0.2 and '20%' is also a breach: one variable written in two forms. tDirtySales has "
           f"{disc_pct} Discount cells typed with a % sign.")
    m.pick("A sheet with columns Jan, Feb, Mar … Dec of sales breaks which law?", laws[:6], "Law 2",
           "The month is one variable spread over 12 columns.")
    m.pick("Which layout is tidy?", ["Wide: one column per quarter", "Long: a Quarter column and a Sales column"],
           "Long: a Quarter column and a Sales column", "Long = one variable per column.")
    m.yn("On Data_DirtySales, look at the Discount column. Do you see both 0.2 and 20% styles?", "Yes",
         "For example cell H12 holds the text 0% while most cells hold numbers such as 0.2: two forms of one variable.", data="tDirtySales")

    m.sec("1.9.4", "Law 3: Atomic Values (One Value per Cell)")
    m.say("Each cell holds a single value that cannot sensibly be split further. Combined values are hard to filter, sort "
          "and count: split them into separate columns.")
    m.grid(["Combined (one cell)", "Atomic (separate columns)"],
           [["Abuja, FCT", "City: Abuja  |  State: FCT"], ["Lagos - Ikeja", "City: Lagos  |  Area: Ikeja (as in block 1.6.7)"],
            ["₦1,399,930", "Sales: 1399930 (a number; ₦ is only a format)"]], spans=[5, 7])
    m.points(["Data › Text to Columns › Delimited (e.g. Comma)", "Flash Fill (Ctrl+E), as in block 1.6.7",
              "Power Query › Split Column (Week 2)"], label="How to split")
    m.pick("'Abuja, FCT' in one cell breaks which law?", laws[:6], "Law 3", "Two values in one cell.")
    m.mc("Which is the atomic way to store ₦1,399,930?", ["The text ₦1,399,930", "The number 1399930 formatted as naira",
                                                         "1,399,930 naira", "One million"], "B", "Store the number; ₦ is a format.")
    m.pick("Which tool from Module 1.6 can split 'Lagos - Ikeja' into the city?", ["Flash Fill", "Freeze Panes", "Print Titles"],
           "Flash Fill", "Block 1.6.7.")

    m.sec("1.9.5", "Law 4: One Header Row")
    m.say("Data starts with exactly one row of unique column names, directly above the first record. Titles, logos and two "
          "stacked header rows confuse Tables, PivotTables and Power Query.")
    m.grid(["", "Column A", "Column B", "Column C"],
           [["Untidy: row 1", "(blank)", "Q1", "(merged over C)"], ["Untidy: row 2", "Store", "Sales", "Profit"],
            ["Tidy: one row", "Store", "Q1_Sales", "Q1_Profit"]], spans=[3, 3, 3, 3])
    m.points(["Short, unique names: Order_Date, Store_Name", "No spaces (use _), no line breaks",
              "Put titles and notes on another sheet", "Never leave a header blank"], label="Good headers")
    m.pick("Which header name follows the rules?", ["Order Date (dd/mm)", "Order_Date", "(blank)", "Date!!"], "Order_Date",
           "Short, no spaces.")
    m.num("How many header rows does tDirtySales have?", 1, "Row 1 only: this law is kept.", data="tDirtySales")
    m.tf("A title typed in row 1 above the headers is good practice.", False, "Titles go on another sheet.")

    m.sec("1.9.6", "Law 5: No Spacer Rows or Blank Columns")
    m.say("A dataset is one continuous block: no empty rows between records and no empty columns between variables. Excel "
          "treats a blank row as the end of the data.")
    m.grid(["Tool", "What one blank row breaks"],
           [["Ctrl+Down", "Stops at the gap (block 1.5.15)"], ["Ctrl+T / Ctrl+A", "Selects only the part above the gap"],
            ["Sort", "Rows below the gap are left behind"], ["Filter", "Rows below the gap are ignored"]], spans=[4, 8])
    m.steps(["On Practice_Dirty select column A.", "F5 › Special › Blanks › OK (block 1.6.14).",
             "Check the selected rows are truly empty.", "Home › Delete › Delete Sheet Rows."],
            label="Worked example: find and remove the blank rows")
    m.num("How many completely empty rows does tDirtySales have?", 15, "Found with Go To Special › Blanks.",
          data="tDirtySales")
    m.pick("Blank rows used 'for spacing' break which law?", laws[:6], "Law 5", "No spacer rows.")
    m.mc("What should you use for spacing instead of empty rows?", ["More empty rows", "Formatting (borders, banding)",
                                                                    "Merged cells", "Nothing"], "B", "Use formatting.")

    m.sec("1.9.7", "Law 6: ISO Dates (yyyy-mm-dd)")
    m.say("Dates are stored as real Excel dates, in one column, shown as yyyy-mm-dd. 04/05/2025 is 4 May in Nigeria and 5 "
          "April in the USA; 2025-05-04 means the same everywhere.")
    m.grid(["As exported", "Problem", "ISO"],
           [["14/05/2025", "Day first: may be read as text", "2025-05-14"], ["04-May-2025", "Text, not a date", "2025-05-04"],
            ["2025.06.10", "Dots: text, not a date", "2025-06-10"], ["2025-03-18", "Already correct", "2025-03-18"]],
           spans=[4, 4, 4], label="Date styles found in tDirtySales (335 rows are not ISO)")
    m.steps(["On Data_DirtySales look down Order_Date.", "Real dates sit on the RIGHT of the cell (block 1.6.1).",
             "Text 'dates' such as 04-May-2025 sit on the LEFT: they are text, not dates."],
            label="Worked example: spot text dates by their alignment")
    m.pick("Write 14/05/2025 in ISO format.", ["2025-05-14", "2025-14-05", "14-05-2025", "05/14/2025"], "2025-05-14",
           "Year, month, day.")
    m.pick("Write 04-May-2025 in ISO format.", ["2025-05-04", "2025-04-05", "04/05/2025", "May 4"], "2025-05-04",
           "Year, month, day.")
    m.pick("A date that sits on the LEFT of its cell is really ...", ["a date", "text"], "text", "Text sits on the left.")

    m.sec("1.9.8", "Law 7: Missing Values: Blank vs Zero")
    m.say("A blank means unknown or not recorded; a zero means the value was measured and is nothing. Never use one for "
          "the other: AVERAGE ignores blanks but includes zeros, so typing 0 for 'not known' drags averages down.")
    sc = pd.DataFrame({"Student": ["Ada", "Bayo", "Chika", "Dayo", "Efe"], "Blank_Used": [70, 80, 90, None, 60],
                       "Zero_Used": [70, 80, 90, 0, 60]})
    t = m.table(sc, "tScores19", "Practice Scores Table (one missing score recorded two ways)",
                label="Practice table: Dayo missed the test. Column B leaves it blank; column C types 0.")
    m.worked([("Average with the blank", f"=AVERAGE({t.rng('Blank_Used')})", 75.0, "dec1", "Ignores the blank: 300 ÷ 4"),
              ("How many scores counted (blank)", f"=COUNT({t.rng('Blank_Used')})", 4, "int", "")],
             label="Worked example: AVERAGE and COUNT on the Blank_Used column")
    m.num(f"Same steps on the Zero_Used column: =AVERAGE({t.rng('Zero_Used')}).", 60.0, "The 0 is counted: 300 ÷ 5.",
          fmt="dec1", formula=f"=AVERAGE({t.rng('Zero_Used')})", data="tScores19")
    m.num(f"=COUNT({t.rng('Zero_Used')}): how many scores are counted?", 5, "The zero counts as a number.",
          formula=f"=COUNT({t.rng('Zero_Used')})", data="tScores19")
    m.pick("A discount of 0 in the data means ...", ["No discount was given", "The discount is unknown"],
           "No discount was given", "Zero is a real measured value.")
    m.tf("You should type N/A in a number column when a value is missing.", False, "Leave it blank.")

    m.sec("1.9.9", "Law 8: Separate Raw Data from Reports")
    m.say("Keep the original data exactly as received, do the work in a separate layer, and build summaries on their own "
          "sheets. If something goes wrong, you can always start again from the raw data.")
    m.grid(["Layer", "Contents", "In this workbook"],
           [["RAW", "Data as received, never edited", "Data_DirtySales (tDirtySales)"],
            ["CLEAN", "The fixed copy", "Practice_Dirty (your copy) or Data_Sales (tSales)"],
            ["REPORT", "Totals and charts, reading from the clean layer", "A summary sheet you build"]], spans=[2, 5, 5])
    lay = ["RAW", "CLEAN", "REPORT"]
    m.pick("Data_DirtySales belongs to which layer?", lay, "RAW", "It is the export as received.", data="tDirtySales")
    m.pick("A sheet of totals and charts belongs to which layer?", lay, "REPORT", "Summaries are the report layer.")
    m.yn("Should you fix errors directly in the raw data sheet?", "No", "Work on a copy or in Power Query.")

    m.sec("1.9.10", "Law 9: Control Your Vocabulary")
    m.say("Each category is written exactly one way, from an agreed list. To Excel, 'Lagos - Ikeja', 'LAGOS - IKEJA' and "
          "'lagos - ikeja' are three different stores in a PivotTable. Hidden spaces count too: ' North-Central' is not "
          "'North-Central'.")
    vc = dirty.Store_Name.dropna()
    m.grid(["Value in tDirtySales", "Rows"], [[v, int((vc == v).sum())] for v in ("Lagos - Ikeja", "lagos - ikeja", "LAGOS - IKEJA")],
           spans=[6, 6], label="One store, three spellings")
    m.points(["Fix existing values: Find & Replace with Match case (block 1.6.14); PROPER and TRIM (Week 2)",
              "Prevent new ones: Data Validation lists (block 1.6.14)"], label="Fix and prevent")
    zsp = int(dirty.Zone.dropna().str.startswith(" ").sum())
    m.num("How many rows spell the store 'lagos - ikeja' (all lower case)?", int((vc == "lagos - ikeja").sum()),
          "From the grid.", extra="Data: the grid in tutor block 1.9.10 above.")
    m.pick("' North-Central' (with a leading space) breaks which law?", laws[6:], "Law 9", "Inconsistent vocabulary.")
    m.pick("Which tool PREVENTS new spelling mistakes?", ["Data Validation", "Freeze Panes", "Sort"], "Data Validation",
           "A drop-down list allows only agreed values.")

    m.sec("1.9.11", "Law 10: Store Calculations, Not Typed Results")
    m.say("Values worked out from the data are calculated with formulas, never typed in. A typed 103% never changes and "
          "nobody can see how it was worked out; =Sales/Target updates and shows its logic in the Formula Bar.")
    st = W.table("tStores25")
    m.worked([("Attainment of Lagos - Ikeja, typed", 1.03, 1.03, "pct", "Hidden logic; goes out of date"),
              ("Attainment of Lagos - Ikeja, formula", "=Data_Stores25!E2/Data_Stores25!H2", st.Attainment[0], "pct",
               "Updates by itself; logic visible")], label="Worked example: typed versus calculated")
    m.num("Same steps for Lagos - Lekki (row 3 of Data_Stores25): type =Data_Stores25!E3/Data_Stores25!H3.",
          st.Attainment[1], "Sales ÷ Target for row 3.", fmt="pct", formula="=Data_Stores25!E3/Data_Stores25!H3",
          data="tStores25")
    m.pick("A margin typed as 20% instead of a formula breaks which law?", laws[6:], "Law 10", "Store calculations, not results.")
    m.tf("Paste Special › Values inside your working data is good practice.", False, "Only for a final snapshot you send out.")

    m.sec("1.9.12", "Laws 11 and 12: No Merged Cells; Document Everything")
    m.say("Law 11: never merge cells inside data (use Center Across Selection, block 1.6.10). Law 12: document what each "
          "file and column means, its unit, its source and every change. A data dictionary lets anyone understand the data.")
    m.grid(["Column", "Meaning", "Unit / type"],
           [["Store_ID", "Store code, ST01-ST12", "Text"], ["Sales", "Total FY2025 sales for the store", "₦, number"],
            ["Target", "Annual sales target for 2025", "₦, number"], ["Attainment", "Sales ÷ Target", "%, formula"]],
           spans=[3, 6, 3], label="A data dictionary for tStores25 (first rows)")
    m.pick("Merged cells inside a data table break which law?", laws[6:], "Law 11", "No merged cells.")
    m.pick("A sheet explaining every column's meaning follows which law?", laws[6:], "Law 12", "Document everything.")
    m.short("In the data dictionary, what is the unit of Attainment? Type it as shown.", "%, formula", "From the grid.",
            alts=("%", "percent", "% formula"), extra="Data: the grid in tutor block 1.9.12 above.")
    m.open("Write one data dictionary line for the Orders column of tStores25 (column, meaning, unit).",
           "Orders | Number of orders the store took in FY2025 | Count, number")
