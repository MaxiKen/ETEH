"""Edition 4 · Week 1 · Modules 1.1 - 1.4 (ideas and words only: no formulas, no functions).

Progression: students read small tables and answer in words; every number they give is read straight off a table.
"""
from __future__ import annotations

import w1_data as W


def naira(x):
    return f"₦{x:,.0f}" if x >= 0 else f"-₦{-x:,.0f}"


def nm(x):
    return f"₦{x / 1e6:,.1f}m" if x >= 0 else f"-₦{-x / 1e6:,.1f}m"


def pc(x, d=1):
    return f"{x * 100:.{d}f}%"


TYPES4 = ["Descriptive", "Diagnostic", "Predictive", "Prescriptive"]


# ====================================================================== 1.1
def m11(m, k):
    ik = W.table("tIkejaLines")
    st = W.table("tStores25")
    yrs = W.table("tYears")

    m.sec("1.1.1", "What is Data?")
    m.say("Data are raw facts that were written down when something happened: a sale at a till, a patient's age, a "
          "student's score. Nobody has added them up, compared them or explained them yet. Even when data sits neatly in "
          "rows and columns, it is still data: each row is just one event as it was recorded.")
    m.say("Think of a market basket with rice, tomatoes, pepper and onions. Those are ingredients (data). Nobody calls them "
          "a meal yet.")
    m.points(["A number: 474430 (the amount of one sale)", "A word: Furniture (a category)",
              "A date: 2025-01-01 (the day of the sale)", "A code: SM-2025-144463 (an order number)"],
             label="Data comes in four common shapes")
    t = m.table(ik, "tIkejaLines", "SuperMart Lagos - Ikeja Sales Lines, January 2025 (first 12 lines)",
                fmts={"Order_Date": "date", "Sales": "naira", "Profit": "naira", "Quantity": "int"},
                label="Example: the first 12 sales lines of the SuperMart Lagos - Ikeja store in January 2025")
    m.say(f"Each row of tIkejaLines is one product sold on one order, exactly as the till recorded it. The first row says: "
          f"order {ik.Order_ID[0]}, on {ik.Order_Date[0]:%Y-%m-%d}, {ik.Category[0]}, sales {naira(ik.Sales[0])}. Nothing has "
          f"been added up or compared, so this whole table is data.")
    m.key("Data = raw facts as recorded. A neat table is still data until something has been summarised or compared.")
    m.mc("What is data?",
         ["Raw facts recorded about events, people or things, before anyone has processed them",
          "A report that explains what the numbers mean", "A decision taken by a manager", "A chart shown at a meeting"], "A",
         "Data is the raw material: facts as they were recorded.")
    m.pick("A cell holds 344 with no heading and no label. Is this data or information?", ["Data", "Information"], "Data",
           "On its own, 344 tells us nothing: we do not know what it counts. It is a raw fact, so it is data.")
    m.tf("A table with neat headers is automatically information.", False,
         "Headers say what each value is, but nothing has been added up or compared. It is still data.")
    m.short(f"Look at the first row of tIkejaLines. What is the Category of that sale?", ik.Category[0],
            f"Read across the first row: Category = {ik.Category[0]}.", data="tIkejaLines")
    m.num("Look at tIkejaLines. How many rows of data (sales lines) does it have? Count the rows under the header.",
          len(ik), "Count the rows below the header row: 12. Each row is one raw fact (one sales line).", data="tIkejaLines")
    m.mc("Which of these is an example of data?",
         ["'Sales grew 20% this year'", "The order number SM-2025-118668", "'Lagos - Ikeja beat its target'",
          "'Furniture makes the least profit'"], "B",
         "An order number is a raw recorded fact. The other three are conclusions drawn from data.")

    m.sec("1.1.2", "What is Information?")
    m.say("Information is data that has been processed (added up, worked out or compared) and put in context, so that it "
          "answers a question. 'Lagos - Ikeja sold ₦146.4m in FY2025, 3.1% above its target' is information: it tells a "
          "manager something useful.")
    m.say("If data is the raw ingredients, information is the pot of jollof rice: the same ingredients, cleaned, cooked and "
          "served so that anyone can enjoy them.")
    t2 = m.table(yrs[["Year", "Sales", "Profit", "Orders"]], "tYears", "SuperMart Sales by Year, 2022-2025",
                 fmts={"Sales": "naira", "Profit": "naira", "Orders": "int", "Year": "gen"},
                 label="Example: 9,994 sales lines turned into four yearly totals (this is information)")
    m.say("tYears was made by adding up all 9,994 SuperMart sales lines for each year. Four rows now answer a real question: "
          "'how much did we sell each year?'")
    m.points(["Data: one sales line for ₦474,430 on 2025-01-01.",
              f"Information: SuperMart sold {naira(yrs.Sales.iloc[-1])} in 2025, more than in any other year.",
              "Data: Final_Score = 69 for one student.", "Information: 1,591 of 5,840 Kingsway students are at risk."],
             label="Data or information? Read these pairs aloud with the class")
    m.key("Information = data + processing + context. It answers a question someone has.")
    m.mc("What is information?",
         ["Any number typed into Excel", "Data that has been processed and put in context so that it answers a question",
          "A list of order numbers", "A file saved in .csv format"], "B",
         "Information is processed data with context: it answers a question.")
    m.pick("'Lagos - Ikeja sold ₦146.4m in 2025, 3.1% above its target.' Data or information?", ["Data", "Information"],
           "Information", "The figure has been worked out and compared with a target, so it is information.")
    m.pick("'A one-line summary: five of our 12 stores made a loss in 2025.' Data or information?",
           ["Data", "Information"], "Information", "It was worked out from the data to answer a question.")
    m.num("In which year did SuperMart have its highest sales? Type the year.", int(yrs.loc[yrs.Sales.idxmax(), "Year"]),
          "Read down the Sales column of tYears: the biggest value is in 2025.", fmt="gen", data="tYears")
    m.num("How many orders did SuperMart have in 2023? Read it from the table.", int(yrs.Orders[1]),
          "Find the 2023 row of tYears and read the Orders column.", data="tYears")
    m.tf("tYears is information because each row is a total worked out from many sales lines.", True,
         "Each row adds up thousands of raw lines to answer 'how much did we sell this year?'")

    m.sec("1.1.3", "Difference Between Data and Information")
    m.say("Data is the input; information is the output. Both can sit in a table: the difference is processing, not layout. "
          "Ask one test question: has anything been added up, worked out or compared to answer a question? If not, it is "
          "still data.")
    m.grid(["", "Data", "Information"],
           [["What it is", "Raw facts as recorded", "Facts processed to answer a question"],
            ["Example", "3,312 FY2025 sales lines", "12 store totals compared with targets"],
            ["Used for", "Input to the analysis; proof", "Output for decisions"],
            ["The test", "Nothing added up or compared", "Answers a question"]], spans=[2, 5, 5],
           label="Data versus information")
    m.grid(["Level", "Meaning", "SuperMart example"],
           [["Wisdom", "The decision you take", "Cap Furniture discounts at 20%"],
            ["Knowledge", "What the information teaches us", "Lines discounted above 20% lost ₦47.6m in FY2025"],
            ["Information", "Processed data with context", "Lagos - Ikeja sold ₦146.4m in FY2025: 103.1% of target"],
            ["Data", "Raw facts", "474430 · 11 · Furniture · 2025-01-01 (one sales line)"]], spans=[2, 4, 6],
           label="The DIKW pyramid: Data › Information › Knowledge › Wisdom (read from the bottom up)")
    m.key("Same table shape, different meaning: processing is what turns data into information.")
    m.mc("What is the main difference between data and information?",
         ["Information is always in a chart", "Information has been processed to answer a question; data has not",
          "Data is always numbers; information is always words", "There is no difference"], "B",
         "The difference is processing, not layout or type.")
    m.pick("Which level of the DIKW pyramid is 'Cap Furniture discounts at 20%'?",
           ["Data", "Information", "Knowledge", "Wisdom"], "Wisdom", "It is the decision taken, the top of the pyramid.")
    m.pick("Which level of the DIKW pyramid is '474430 · 11 · Furniture'?", ["Data", "Information", "Knowledge", "Wisdom"],
           "Data", "Raw values from one sales line: the bottom of the pyramid.")
    m.pick("Data or information? '11' in the Quantity column of one sales line.", ["Data", "Information"], "Data",
           "One raw value from one line: data.")
    m.yn("Can information be stored in a table with rows and columns?", "Yes",
         "Yes. tYears is a table and it is information, because each row is a worked-out total.")

    m.sec("1.1.4", "What is Data Analytics?")
    m.say("Data analytics is the process of examining, cleaning, changing and summarising data to find useful information, "
          "draw conclusions and support decisions. In simple words: ask a question, find the data that answers it, work it "
          "out carefully and explain what it means, so someone can decide better.")
    m.say("A doctor does not guess. She orders tests (data), reads the results (analysis) and prescribes treatment "
          "(decision). Analytics does the same for organisations.")
    m.grid(["Year", "Sales", "Margin", "What analytics tells us"],
           [[2024, naira(yrs.Sales[2]), pc(yrs.Margin[2]), ""],
            [2025, naira(yrs.Sales[3]), pc(yrs.Margin[3]),
             f"Sales grew {pc(yrs.Growth[3])} in 2025, but the margin (profit kept from each ₦1 of sales) slipped."]],
           spans=[2, 3, 2, 5], label="Example: analytics turns 9,994 lines into one short story")
    m.key("Analytics = question › data › careful working › explanation › decision.")
    m.mc("Which sentence best describes data analytics?",
         ["Typing data into a spreadsheet", "Examining data to find patterns and answer questions that support decisions",
          "Buying a bigger computer", "Designing a company logo"], "B", "Analytics turns data into answers that help people decide.")
    m.tf("Data analytics always starts with a question.", True, "Without a question you do not know which data to use.")
    m.mc("In the doctor analogy, what plays the part of the data?",
         ["The prescription", "The test results", "The hospital building", "The doctor's car"], "B",
         "Test results are the recorded facts the doctor analyses.")

    m.sec("1.1.5", "Why Do We Analyse Data?")
    m.say("Organisations analyse data to stop guessing. Data shows what is working, what is failing and where to put "
          "limited money, staff and time.")
    m.points(["Measure performance against targets", "Spot problems early, before they grow",
              "Explain the causes of good and bad results", "Forecast demand and plan ahead",
              "Choose between options and check the result afterwards"], label="Five reasons to analyse data")
    loss = st[st.Profit < 0].sort_values("Profit")
    m.grid(["Store", "Sales", "Profit"], [[r.Store_Name, naira(r.Sales), naira(r.Profit)] for r in loss.itertuples()],
           spans=[5, 4, 3], label="Example: the chain made a healthy profit in FY2025, yet these stores lost money")
    m.say(f"SuperMart made {nm(st.Profit.sum())} profit in FY2025, but {len(loss)} of its 12 stores lost money. You only "
          f"see this when you look at the data store by store.")
    m.mc("Which is NOT one of the five reasons to analyse data?",
         ["Spot problems early", "Measure performance against targets", "Make the spreadsheet colourful",
          "Choose between options"], "C", "Colour is presentation, not a reason to analyse.")
    m.num("In the example above, how many stores lost money in FY2025?", len(loss),
          "Count the rows of the loss-making stores table above.", extra="Data: the grid in tutor block 1.1.5 above.")
    m.short("Which store made the biggest loss? Type the store name.", loss.Store_Name.iloc[0],
            "The most negative profit in the grid belongs to this store.", extra="Data: the grid in tutor block 1.1.5 above.")

    m.sec("1.1.6", "Data Analytics in Everyday Life")
    m.say("You already use analytics every day. Each time you decide from past numbers rather than a hunch, that is "
          "analytics.")
    m.grid(["Situation", "Data used", "Decision"],
           [["Bank app spending summary", "Your debit transactions by category", "Cut spending on the biggest category"],
            ["Map app traffic", "Live speed of phones on each road", "Take the faster route to work"],
            ["Online shop suggestions", "What similar shoppers bought", "Show products you are likely to buy"],
            ["Weather forecast", "Years of temperature and rainfall records", "Carry an umbrella today"],
            ["Fuel budgeting", "Litres bought and kilometres driven", "Plan the monthly fuel budget"]], spans=[3, 5, 4])
    m.steps(["Name the decision (for example: which route to take to work).",
             "Name the data that helps you decide (live traffic speeds).",
             "Say what you compare (minutes on each route).",
             "State the decision (take the faster route)."], label="How to describe any everyday use of analytics")
    m.mc("A map app suggests the fastest route. What data does it use?",
         ["Your favourite colour", "Live speed of phones on each road", "The price of fuel last year", "Your shoe size"], "B",
         "Live speeds on each road are the data behind the suggestion.")
    m.yn("Is checking your bank app to see where your money went this month an example of analytics?", "Yes",
         "You use recorded transactions to understand your spending.")
    m.open("Describe one decision you made this week using numbers: the decision, the data and what you compared.",
           "Example: I chose a data plan. Data: my usage over the last three months. Compared: GB used against each plan's "
           "price. Decision: the 10GB plan.")

    m.sec("1.1.7", "Data Analytics in Business and Organisations")
    m.say("Every department asks questions that data can answer. These are the five organisations whose data you will use "
          "all through this bootcamp.")
    m.grid(["Organisation", "Typical question", "Data"],
           [["SuperMart Retail (12 stores)", "Which stores missed their sales target?", "9,994 sales lines, 2022-2025"],
            ["SuperMart Online marketplace", "Which payment methods do buyers prefer?", "11,000 orders, 5 linked tables"],
            ["Kingsway University", "Which students are at risk of failing?", "5,840 student records"],
            ["Mercyland Specialist Hospital", "Which departments have most readmissions?", "58,856 admissions, 2019-2024"],
            ["Atlantic Pearl Hotel, Lekki", "Which booking channels cancel most?", "38,400 reservations, 2023-2024"]],
           spans=[4, 5, 3])
    m.mc("Which organisation in this bootcamp is a hospital?",
         ["SuperMart Retail", "Kingsway University", "Mercyland Specialist Hospital", "Atlantic Pearl Hotel"], "C",
         "Mercyland is the hospital; Kingsway is the university; Atlantic Pearl is the hotel.")
    m.pick("Which organisation would ask 'Which booking channels cancel most?'",
           ["SuperMart Retail", "Kingsway University", "Mercyland Hospital", "Atlantic Pearl Hotel"], "Atlantic Pearl Hotel",
           "Bookings and cancellations belong to the hotel.")
    m.short("How many stores does SuperMart Retail have? Type the number as a word or digits.", "12",
            "The table says SuperMart Retail (12 stores).", alts=("twelve",))

    m.sec("1.1.8", "The Role of a Data Analyst")
    m.say("A data analyst collects, cleans, analyses and explains data to answer business questions, and shares the "
          "findings so people can decide. An analyst is like a translator between the numbers and the managers.")
    m.points(["Agree the question with the person who asked (the stakeholder)", "Find, import and clean the data",
              "Calculate, compare and spot patterns", "Build reports, charts and dashboards",
              "Explain the findings and recommend actions"], label="What an analyst does, in order")
    m.grid(["Type of skill", "Examples"],
           [["Technical", "Excel, Power Query, PivotTables, SQL, Power BI, basic statistics"],
            ["Business", "Domain knowledge, asking good questions, understanding targets"],
            ["People", "Clear writing, presenting, listening, honesty about limits"]], spans=[3, 9])
    m.mc("What is the FIRST thing an analyst should do?",
         ["Build a chart", "Agree the question with the stakeholder", "Buy new software", "Delete old data"], "B",
         "Agreeing the question first makes sure the answer is useful.")
    m.pick("Clear writing and presenting are which type of skill?", ["Technical", "Business", "People"], "People",
           "Communication skills are people skills.")
    m.pick("Excel and Power Query are which type of skill?", ["Technical", "Business", "People"], "Technical",
           "Tools are technical skills.")
    m.yn("Should an analyst be honest about the limits of the data?", "Yes",
         "Honesty about limits is part of the analyst's people skills.")

    m.sec("1.1.9", "Data Analyst vs Data Scientist vs Business Analyst")
    m.say("All three work with data, but they answer different questions. In a football club: the analyst reports last "
          "match's statistics, the data scientist builds a model that predicts injuries, and the business analyst "
          "redesigns how tickets are sold.")
    m.grid(["", "Data Analyst", "Data Scientist", "Business Analyst"],
           [["Main question", "What happened and why?", "What will happen? Can we automate it?",
             "How should the process or system work?"],
            ["Typical work", "Clean data, summarise, report, dashboards", "Statistics, machine learning, prediction models",
             "Gather requirements, map processes"],
            ["Main tools", "Excel, SQL, Power BI", "Python or R, SQL, cloud", "Process maps, documents, workshops"],
            ["Output", "Reports and recommendations", "Models and predictions", "Requirements and process designs"]],
           spans=[2, 3, 4, 3])
    m.steps(["Read the task.", "Ask: is the output a report of what happened (analyst), a prediction model (scientist), "
             "or a process design (business analyst)?", "Check the tools named: Excel and dashboards point to the analyst."],
            label="How to tell the three roles apart")
    roles = ["Data Analyst", "Data Scientist", "Business Analyst"]
    m.pick("Which role? Build a weekly sales dashboard for store managers.", roles, "Data Analyst",
           "A report of what happened is analyst work.")
    m.pick("Which role? Build a model that predicts which students will fail.", roles, "Data Scientist",
           "Prediction models are data science.")
    m.pick("Which role? Design the steps of a new hotel check-in process.", roles, "Business Analyst",
           "Designing a process is business analysis.")
    m.pick("Which role? Clean the raw sales export and report sales by store.", roles, "Data Analyst",
           "Cleaning and reporting is the analyst's daily work.")

    m.sec("1.1.10", "Analytical Thinking and Problem-Solving")
    m.say("Analytical thinking means breaking a big problem into smaller parts, checking the evidence for each part and "
          "reasoning step by step to a conclusion. A mechanic does not replace the whole engine because of a noise: he "
          "checks one part at a time.")
    m.points(["Define the problem", "Break it into parts", "Gather evidence", "Test each idea", "Conclude and act"],
             label="The problem-solving cycle")
    m.grid(["Part to check", "Evidence (FY2025)"],
           [["Which stores?", "5 of 12 stores lost money; Abuja - Wuse lost ₦8.8m"],
            ["Which category?", "Furniture margin only 1.4% (Technology 18.7%)"],
            ["Which discounts?", "Lines discounted above 20% lost ₦47.6m"]], spans=[4, 8],
           label="Example: breaking down 'Why is profit low?'")
    m.mc("What is the second step of the problem-solving cycle?",
         ["Conclude and act", "Break the problem into parts", "Buy software", "Make a chart"], "B",
         "Define › Break into parts › Gather evidence › Test › Conclude.")
    m.tf("A good analyst checks one part of a problem at a time.", True, "Like the mechanic, test one part at a time.")
    m.short("In the example, which category had the lowest margin? Type the category name.", "Furniture",
            "The evidence row says Furniture margin was only 1.4%.", extra="Data: the grid in tutor block 1.1.10 above.")

    m.sec("1.1.11", "Asking the Right Questions Before Analysing Data")
    m.say("A clear question saves hours. Before touching the data, agree exactly what is being asked: which measure, for "
          "whom, over what period and compared with what. A perfect answer to the wrong question is wasted work.")
    m.grid(["Vague question", "Sharp question (specific, measurable, time-bound)"],
           [["How are sales?", "Which stores missed their FY2025 sales target, and by how much?"],
            ["Are students doing well?", "What share of students in each faculty is at risk this semester?"],
            ["Is the hospital busy?", "On how many days in 2023 was bed occupancy 95% or higher?"],
            ["Do customers cancel?", "What is the cancellation rate for each booking channel?"]], spans=[4, 8])
    m.points(["What decision will the answer support?", "Which measure, and in what unit?",
              "Which period, and compared with what (target, last year)?"], label="Three questions to ask first")
    m.mc("Which question is the SHARPEST?",
         ["How are sales?", "Is the business OK?", "Which stores missed their FY2025 sales target, and by how much?",
          "What about the stores?"], "C", "It names the measure, the period and the comparison.")
    m.pick("'Are students doing well?' Vague or sharp?", ["Vague", "Sharp"], "Vague", "No measure, no period, no comparison.")
    m.yn("Should you start building before the stakeholder agrees the question?", "No",
         "Agree the question first; otherwise you may answer the wrong question.")
    m.open("Rewrite the vague question 'Is the hotel doing well?' as a sharp question.",
           "For example: What was the hotel's cancellation rate for each booking channel in 2024, compared with 2023?")

    m.sec("1.1.12", "Understanding Business Problems and Translating Them into Analytical Questions")
    m.say("Managers describe problems in business words. The analyst rewrites each one as a question that data can "
          "answer, then names the data needed and the measure to work out.")
    m.grid(["Step", "Example"],
           [["Business problem", "'Profit is falling though sales grow'"],
            ["Analytical question", "'Which category's margin fell from 2024 to 2025?'"],
            ["Data needed", "Sales lines: Category, Year, Sales, Profit"],
            ["Measure", "Margin = Profit ÷ Sales (you will learn to work it out in Module 1.8)"]], spans=[3, 9])
    cat = W.table("tCat25")
    m.grid(["Category", "Margin 2024", "Margin 2025"], [[r.Category, pc(r.Margin_2024), pc(r.Margin)] for r in cat.itertuples()],
           spans=[4, 4, 4], label="The answer, read from the data")
    m.mc("What does the analyst do with a business problem?",
         ["Ignore it", "Rewrite it as a question data can answer", "Send it to IT", "Turn it into a chart at once"], "B",
         "The analyst translates the problem into an analytical question.")
    m.short("Which category's margin fell the most from 2024 to 2025? Type the category.", "Furniture",
            "Furniture fell from 3.5% to 1.4%; Office Supplies fell less; Technology rose.",
            extra="Data: the 'answer' grid in tutor block 1.1.12 above.")
    m.pick("Did the Technology margin rise or fall from 2024 to 2025?", ["Rise", "Fall"], "Rise",
           "Technology went from 17.6% to 18.7%: it rose.", extra="Data: the grid in tutor block 1.1.12 above.")

    m.sec("1.1.13", "General Knowledge and Domain Knowledge")
    m.say("General knowledge is a broad understanding of how the world works. Domain knowledge is special knowledge of one "
          "industry: its processes, terms and what 'normal' looks like. Anyone can see a temperature of 39°C (general); a "
          "nurse knows at once it is a fever that needs action (domain).")
    m.grid(["What the data shows", "General knowledge says", "Domain knowledge adds"],
           [["Q4 is 38.2% of SuperMart's FY2025 sales", "Festive season: people buy more", "Order stock and staff for Q4 early"],
            ["Bed occupancy 95% or higher on 63 days in 2023", "The hospital was very busy",
             "Above about 85% is widely seen as a safety risk"],
            ["Online travel agent bookings: 37.8% cancelled", "Many people change plans", "Overbook carefully; ask for deposits"]],
           spans=[4, 4, 4])
    m.mc("Knowing that a hospital worries about patients who come back within 30 days is an example of ...",
         ["General knowledge", "Domain knowledge", "Excel knowledge", "No knowledge"], "B",
         "It is special knowledge of how hospitals work.")
    m.pick("'People buy more during the festive season.' General or domain knowledge?", ["General", "Domain"], "General",
           "Most people know this.")
    m.pick("'Bed occupancy above about 85% is a safety risk.' General or domain knowledge?", ["General", "Domain"], "Domain",
           "This is hospital management knowledge.")

    m.sec("1.1.14", "Making Decisions Based on Data Rather Than Assumptions")
    m.say("An assumption is a belief nobody has checked. A data-driven decision tests the belief against the evidence "
          "first. Often the data agrees; sometimes it surprises you. 'This road is always faster' is an assumption; checking "
          "the map app before you leave is data-driven.")
    m.grid(["Assumption", "What the data shows (FY2025)"],
           [["Discounts always help the business", "Lines discounted above 20% lost ₦47.6m"],
            ["A store that beats its target is profitable", "Benin City: 105.3% of target, yet a ₦0.7m loss"],
            ["Every store is profitable", "5 of 12 stores lost money"]], spans=[5, 7])
    m.steps(["Write the assumption down.", "Find the column in the data that tests it.", "Look at the evidence.",
             "Keep, change or drop the assumption."], label="How to test an assumption")
    m.tf("An assumption is a belief that has already been checked against data.", False,
         "An assumption has NOT been checked yet.")
    m.mc("Which shows a data-driven decision?",
         ["'I always take this road'", "Checking the map app before leaving", "Following the crowd", "Guessing"], "B",
         "Checking evidence before deciding is data-driven.")
    m.yn("Benin City beat its target. Did it make a profit in FY2025?", "No",
         "The grid shows a ₦0.7m loss even though it beat its target.", extra="Data: the grid in tutor block 1.1.14 above.")


# ====================================================================== 1.2
def m12(m, k):
    yrs = W.table("tYears")
    db = W.table("tDiscBand")

    m.sec("1.2.1", "Descriptive Analytics: What Happened")
    m.say("Descriptive analytics summarises past data to describe what happened: totals, averages, counts, percentages and "
          "trends. It is the report card: sales last year, number of students, admissions per month. Most of an analyst's "
          "daily work is descriptive.")
    m.say("Like checking your bank statement at the end of the month: it tells you exactly where the money went.")
    m.grid(["Year", "Sales", "Orders"], [[int(r.Year), naira(r.Sales), f"{r.Orders:,}"] for r in yrs.itertuples()],
           spans=[2, 5, 5], label="Example: SuperMart sales by year (descriptive: what happened)")
    m.key("Descriptive = WHAT HAPPENED (looking back).")
    m.mc("Which question does descriptive analytics answer?",
         ["Why did it happen?", "What happened?", "What might happen?", "What should we do?"], "B",
         "Descriptive describes the past.")
    m.pick("'Sales were ₦733.2m in 2025.' Which type of analytics?", TYPES4, "Descriptive", "A summary of the past.")
    m.num("Read the grid: how many orders did SuperMart have in 2025?", int(yrs.Orders.iloc[-1]),
          "Find the 2025 row and read Orders.", extra="Data: the grid in tutor block 1.2.1 above.")
    m.tf("Most of an analyst's daily work is descriptive.", True, "Reports and summaries of the past are the bulk of the job.")

    m.sec("1.2.2", "Diagnostic Analytics: Why It Happened")
    m.say("Diagnostic analytics looks for the causes of a result, by drilling down (looking inside the total), comparing "
          "groups and looking for relationships. Descriptive says 'margin fell'; diagnostic asks 'why?'")
    m.say("A doctor who sees a fever (what happened) runs tests to find out whether it is malaria or typhoid (why).")
    m.grid(["Discount band", "Lines", "Sales", "Profit"],
           [[r.Discount_Band, f"{r.Lines:,}", naira(r.Sales), naira(r.Profit)] for r in db.itertuples()],
           spans=[3, 2, 4, 3], label="Example: drilling into FY2025 profit by discount band")
    m.say(f"The {db.Lines[2]:,} lines discounted above 20% LOST {nm(-db.Profit[2])}. That is a strong clue to why profit "
          f"is low.")
    m.warn("Two things moving together is a clue, not proof. Check other explanations before naming a cause.")
    m.pick("'Why did Furniture margin fall?' Which type of analytics?", TYPES4, "Diagnostic", "It asks for a cause.")
    m.pick("Which discount band made a loss in FY2025?", list(db.Discount_Band), "Above 20%",
           "Its profit is negative.", extra="Data: the grid in tutor block 1.2.2 above.")
    m.tf("If two things move together, one has definitely caused the other.", False,
         "Moving together is a clue, not proof.")

    m.sec("1.2.3", "Predictive Analytics: What Might Happen")
    m.say("Predictive analytics uses past data and patterns to estimate what is likely to happen next. If sales rise every "
          "Q4, we expect next Q4 to be strong too. Predictions are estimates, never certainties, like a weather forecast.")
    m.grid(["Quarter", "Sales", "Share of year"],
           [["Q1", "₦123.1m", "16.8%"], ["Q2", "₦133.8m", "18.2%"], ["Q3", "₦196.3m", "26.8%"], ["Q4", "₦280.1m", "38.2%"]],
           spans=[3, 5, 4], label="FY2025 sales by quarter: a repeating pattern to predict from")
    m.points(["Trend: the general direction over time", "Seasonality: a pattern that repeats every year",
              "Forecast error: how far the forecast was from what really happened (Week 4 goes deeper)"],
             label="Key ideas")
    m.pick("'How much will we sell in Q4 2026?' Which type of analytics?", TYPES4, "Predictive", "It asks about the future.")
    m.pick("Which quarter had the biggest sales in FY2025?", ["Q1", "Q2", "Q3", "Q4"], "Q4",
           "Q4 had ₦280.1m, 38.2% of the year.", extra="Data: the grid in tutor block 1.2.3 above.")
    m.mc("A pattern that repeats every year is called ...", ["Trend", "Seasonality", "Error", "Average"], "B",
         "Seasonality repeats each year (e.g. festive Q4).")
    m.tf("A prediction is always exactly right.", False, "Predictions are estimates with some error.")

    m.sec("1.2.4", "Prescriptive Analytics: What Should Be Done")
    m.say("Prescriptive analytics recommends the best action by comparing options and their likely results. A map app does "
          "not just predict traffic; it recommends the fastest route. A recommendation is only as good as its assumptions, "
          "so always state them.")
    m.grid(["Furniture discount cap", "No volume lost", "25% volume lost", "50% volume lost"],
           [["10%", "+₦35.57m", "+₦30.60m", "+₦25.63m"], ["20%", "+₦17.96m", "+₦17.85m", "+₦17.73m"],
            ["30%", "+₦8.15m", "+₦9.52m", "+₦10.89m"]], spans=[3, 3, 3, 3],
           label="Example: profit gain for each discount cap (the volume lost is an assumption)")
    m.pick("'What discount cap should we set?' Which type of analytics?", TYPES4, "Prescriptive", "It recommends an action.")
    m.mc("Why must a recommendation state its assumptions?",
         ["To make it longer", "Because the result depends on them", "Because managers like reading", "It does not need to"],
         "B", "If the assumptions are wrong, the result changes.")
    m.short("In the grid, what profit gain does a 20% cap give if no volume is lost? Type it as shown, e.g. +₦1.00m.",
            "+₦17.96m", "Row 20%, column 'No volume lost'.", alts=("₦17.96m", "17.96m", "+17.96m", "17.96"),
            extra="Data: the grid in tutor block 1.2.4 above.")

    m.sec("1.2.5", "Practical Examples of Each Type")
    m.say("The four types build on each other. Each step answers a harder question and adds more value: "
          "Descriptive › Diagnostic › Predictive › Prescriptive.")
    m.grid(["Type", "Everyday example", "Business example"],
           [["Descriptive", "How much did I spend on transport last month?", "What were sales per store in FY2025?"],
            ["Diagnostic", "Why was my phone bill high?", "Why did Furniture margin fall?"],
            ["Predictive", "Will my data plan last till month end?", "How much will we sell in Q4 2026?"],
            ["Prescriptive", "Which data plan should I buy?", "What discount cap should we set?"]], spans=[2, 5, 5])
    m.steps(["Look for the question word.", "'What happened / how much / how many' (past) › Descriptive.",
             "'Why' › Diagnostic.", "'Will / how much will' (future) › Predictive.",
             "'Which should we / what should we do' › Prescriptive."], label="How to name the type of any question")
    m.pick("'Why was my phone bill high?'", TYPES4, "Diagnostic", "A 'why' question.")
    m.pick("'Will my data plan last till month end?'", TYPES4, "Predictive", "A question about the future.")
    m.pick("'Which data plan should I buy?'", TYPES4, "Prescriptive", "It asks what to do.")
    m.pick("'How many patients were admitted in 2023?'", TYPES4, "Descriptive", "A count of the past.")
    m.mc("Which type usually adds the MOST value?", TYPES4, "D", "Prescriptive goes furthest: it says what to do.")

    m.sec("1.2.6", "Applying the Four Types to Retail, University and Hospital Datasets")
    m.say("The same four questions work in any sector. These are real results from our three main datasets.")
    m.grid(["", "SuperMart Retail", "Kingsway University", "Mercyland Hospital (2023)"],
           [["Descriptive", "FY2025 sales ₦733.2m; margin 12.7%", "5,840 students; 1,591 at risk",
             "12,626 admissions; readmission 8.7%"],
            ["Diagnostic", "Discounts above 20% lost ₦47.6m", "At-risk share highest in Engineering (36.8%)",
             "Cardiology has the highest readmission rate (14.1%)"],
            ["Predictive", "Q4 brings 38% of the year's sales", "Low attendance flags likely failure early",
             "Occupancy peaks mid-year (June 98.1%)"],
            ["Prescriptive", "Cap Furniture discounts at 20%: about +₦17.9m", "Offer tutoring to flagged students first",
             "Plan extra staffed beds before peak months"]], spans=[2, 3, 3, 4])
    m.pick("'Offer tutoring to flagged students first.' Which type?", TYPES4, "Prescriptive", "A recommended action.")
    m.pick("'Cardiology has the highest readmission rate.' Which type?", TYPES4, "Diagnostic",
           "It explains where the problem sits.")
    m.short("Which Kingsway faculty has the highest at-risk share? Type the faculty name.", "Engineering",
            "Row Diagnostic, column Kingsway University.", extra="Data: the grid in tutor block 1.2.6 above.")
    m.num("How many students does Kingsway University have?", 5840, "Row Descriptive, column Kingsway University.",
          extra="Data: the grid in tutor block 1.2.6 above.")


# ====================================================================== 1.3
def m13(m, k):
    stages = ["Define", "Collect", "Clean", "Transform", "Analyse", "Interpret", "Visualise", "Communicate"]

    m.sec("1.3.1", "Understanding the Problem and Defining Objectives")
    m.say("Every project has eight stages. It starts by defining the problem: a clear statement of what the analysis must "
          "find out, for whom and by when. A good objective is SMART: Specific, Measurable, Achievable, Relevant and "
          "Time-bound. If the objective is fuzzy, every later stage goes the wrong way.")
    m.grid(["Stage", *[str(i) for i in range(1, 9)]], [["Name", *stages]], spans=[2, 1, 1, 2, 1, 1, 2, 1, 1],
           label="The eight stages of the analytics process")
    m.grid(["", "Objective"], [["Fuzzy", "Look at the store data."],
                               ["SMART", "By Friday, identify which of the 12 stores missed their FY2025 sales target and by "
                                         "how much, for the Head of Sales."]], spans=[2, 10])
    m.grid(["Letter", "Means", "In the SMART example"],
           [["S", "Specific", "Which stores missed target"], ["M", "Measurable", "By how much (₦)"],
            ["A", "Achievable", "We have the store data"], ["R", "Relevant", "The Head of Sales needs it"],
            ["T", "Time-bound", "By Friday; FY2025"]], spans=[2, 3, 7], label="SMART, letter by letter")
    m.mc("What is the FIRST stage of the analytics process?", ["Clean", "Define", "Visualise", "Analyse"], "B",
         "Everything starts with defining the problem.")
    m.pick("What does the T in SMART stand for?", ["Typical", "Time-bound", "Tested", "Total"], "Time-bound",
           "Time-bound: it says by when.")
    m.pick("'Look at the store data.' Fuzzy or SMART?", ["Fuzzy", "SMART"], "Fuzzy", "No measure, no deadline, no audience.")
    m.pick("Which stage comes straight after Clean?", stages, "Transform", "Define › Collect › Clean › Transform › ...")
    m.pick("Which stage is last?", stages, "Communicate", "The process ends by communicating the findings.")

    m.sec("1.3.2", "Data Collection and Sources")
    m.say("Data collection is gathering the data the objective needs. Primary data is collected by you, for this purpose "
          "(for example a survey). Secondary data was collected by someone else for another purpose (for example published "
          "statistics). Most analysis uses internal data that systems record automatically.")
    m.grid(["Source", "Example in this bootcamp", "Type"],
           [["Till / point-of-sale system", "SuperMart sales lines (tSales)", "Internal"],
            ["Student records system", "Kingsway student records (tStudents)", "Internal"],
            ["Hospital admissions system", "Mercyland admissions (tAdmissions23)", "Internal"],
            ["Online booking engine", "Atlantic Pearl bookings (tBookings)", "Internal"],
            ["Survey", "ETEH Talent Salary Survey (tSalary)", "Primary"],
            ["Published statistics", "Inflation or population figures", "External, secondary"]], spans=[4, 5, 3])
    m.pick("A survey you design and send out yourself gives ...", ["Primary data", "Secondary data"], "Primary data",
           "You collected it for this purpose.")
    m.pick("Population figures published by the government are ...", ["Primary data", "Secondary data"], "Secondary data",
           "Someone else collected them for another purpose.")
    m.mc("Where do SuperMart's sales lines come from?",
         ["A survey", "The till / point-of-sale system", "A newspaper", "A weather station"], "B",
         "The till records every sale automatically.")
    m.yn("Should you first ask whether the data already exists before collecting new data?", "Yes",
         "Most analysis uses data that systems already record.")

    m.sec("1.3.3", "Manual Data Entry and Data Import")
    m.say("Small data can be typed in by hand. Anything larger, or anything that already exists in a system, should be "
          "imported: it is faster and avoids typing errors.")
    m.grid(["", "Manual entry", "Import"],
           [["Use for", "A few values: targets, a short list", "Files and system exports"],
            ["Speed", "Slow", "Fast, and repeatable"], ["Main risk", "Typing errors", "Wrong types: dates, leading zeros"]],
           spans=[2, 5, 5])
    m.steps(["Data tab › Get Data › From File › From Text/CSV.", "Choose the file; check the preview and the column types.",
             "Click Load (or Transform Data to clean it first; Week 2 teaches this)."], label="How to import a CSV file")
    m.warn("Double-clicking a CSV lets Excel guess the types: codes like 007 lose their zeros and dates can swap day and "
           "month.")
    m.pick("You need to enter 12 monthly targets. Manual entry or import?", ["Manual entry", "Import"], "Manual entry",
           "Only a few values: typing is fine.")
    m.pick("You need 9,994 sales lines from the till system. Manual entry or import?", ["Manual entry", "Import"], "Import",
           "Large data that already exists should be imported.")
    m.mc("What can go wrong when you double-click a CSV file to open it?",
         ["Nothing", "Codes like 007 can lose their zeros", "The file is deleted", "Excel closes"], "B",
         "Excel guesses the types and drops leading zeros.")
    m.short("Which Excel tab holds Get Data? Type the tab name.", "Data", "Data tab › Get Data.", alts=("Data tab",))

    m.sec("1.3.4", "Connecting to Files, Folders and Databases")
    m.say("Instead of copying data in, Excel can CONNECT to it. A connection remembers where the data lives, so one click "
          "on Refresh brings in the latest version. Power Query, which builds these connections, is taught in Week 2: here "
          "you only learn the routes.")
    m.grid(["Source", "Route (Data › Get Data ›)", "Example"],
           [["Workbook", "From File › From Workbook", "A store's monthly sales workbook"],
            ["Text / CSV", "From File › From Text/CSV", "SuperMart sales export (.csv)"],
            ["Folder", "From File › From Folder", "12 monthly files combined into one table"],
            ["Database", "From Database (or ODBC)", "SuperMart_Online.db, used in Week 3"],
            ["Web", "From Other Sources › From Web", "A table on a statistics web page"]], spans=[2, 5, 5])
    m.mc("What is the main advantage of a connection over copy and paste?",
         ["It is more colourful", "Refresh brings in the latest data with one click", "It deletes old data", "None"], "B",
         "A connection remembers where the data lives.")
    m.pick("You must combine 12 monthly files in one folder. Which route?",
           ["From Workbook", "From Text/CSV", "From Folder", "From Web"], "From Folder", "From Folder combines many files.")
    m.tf("Power Query is taught in full in Week 2.", True, "Week 1 only shows the routes.")

    m.sec("1.3.5", "Data Cleaning and Preparation")
    m.say("Data cleaning is finding and fixing (or removing) errors so the data is accurate, complete and consistent. Real "
          "exports are messy, and wrong inputs give wrong answers. It is like picking stones out of beans before cooking.")
    m.grid(["Problem", "Example from the dirty SuperMart file", "Fix (taught later)"],
           [["Inconsistent case", "LAGOS - IKEJA instead of Lagos - Ikeja", "Make the text case the same"],
            ["Number stored as text", "₦1,399,930 typed as text in Sales (234 rows)", "Remove ₦ and commas; convert"],
            ["Mixed date formats", "14/05/2025 and 04-May-2025 (335 rows)", "Convert to real dates"],
            ["Extra spaces", "' North-Central' in Zone", "Remove the extra spaces"],
            ["Duplicates and blank rows", "60 repeated records; 15 empty rows", "Remove duplicates; delete blanks"]],
           spans=[3, 5, 4])
    m.mc("Why do we clean data before analysing it?",
         ["To make the file bigger", "Because wrong inputs give wrong answers", "Because Excel needs it to open",
          "To add colours"], "B", "Messy data gives wrong results.")
    m.pick("' North-Central' (with a space in front) is an example of ...",
           ["Extra spaces", "Duplicates", "Mixed dates", "Inconsistent case"], "Extra spaces", "There is a space before N.")
    m.pick("LAGOS - IKEJA and Lagos - Ikeja in the same column is an example of ...",
           ["Extra spaces", "Duplicates", "Mixed dates", "Inconsistent case"], "Inconsistent case",
           "Same name, different capital letters.")
    m.num("How many duplicate records were found in the dirty SuperMart file? Read it from the grid.", 60,
          "Row 'Duplicates and blank rows'.", extra="Data: the grid in tutor block 1.3.5 above.")

    m.sec("1.3.6", "Data Transformation and Organisation")
    m.say("Transformation changes the shape or format of clean data so it is ready for analysis: adding new columns, "
          "grouping, reshaping and combining tables. Cleaning fixes what is wrong; transformation adds what is missing.")
    m.grid(["Start with", "Create", "Taught in"],
           [["Order_Date", "Year, Month, Quarter", "Week 2"], ["Sales, Profit", "Margin", "Module 1.8"],
            ["Discount", "Discount band (none, 1-20%, above 20%)", "Week 2"],
            ["Lines per store", "One row per store (totals)", "Week 2 (PivotTables)"],
            ["Sales + store list", "Sales with Zone and Target added", "Week 2 (lookups)"]], spans=[3, 6, 3])
    m.pick("Fixing 'LAGOS - IKEJA' to 'Lagos - Ikeja' is ...", ["Cleaning", "Transformation"], "Cleaning",
           "It fixes something wrong.")
    m.pick("Adding a Year column worked out from Order_Date is ...", ["Cleaning", "Transformation"], "Transformation",
           "It adds something new the question needs.")
    m.tf("Cleaning fixes what is wrong; transformation adds what is missing.", True, "That is the difference.")

    m.sec("1.3.7", "Data Analysis")
    m.say("Data analysis applies calculations to answer the question: adding up, comparing, ranking, grouping and finding "
          "trends.")
    m.points(["Aggregate: total, average, count", "Compare: against target or last year",
              "Rank: best and worst performers", "Segment: by store, category or channel", "Trend: change over time"],
             label="Five core techniques")
    st = W.table("tStores25").sort_values("Attainment").head(5)
    m.grid(["Store", "Sales", "Target", "Attainment (sales ÷ target)"],
           [[r.Store_Name, naira(r.Sales), naira(r.Target), pc(r.Attainment)] for r in st.itertuples()], spans=[4, 3, 3, 2],
           label="Example (compare + rank): the 5 stores furthest below their FY2025 target")
    m.pick("'Which store is best?' uses which technique?", ["Aggregate", "Compare", "Rank", "Segment", "Trend"], "Rank",
           "Putting stores in order is ranking.")
    m.pick("'Sales by category' uses which technique?", ["Aggregate", "Compare", "Rank", "Segment", "Trend"], "Segment",
           "Splitting by a group is segmenting.")
    m.short("In the grid, which store is furthest below its target? Type the store name.", st.Store_Name.iloc[0],
            "It has the lowest attainment in the grid.", extra="Data: the grid in tutor block 1.3.7 above.")

    m.sec("1.3.8", "Interpretation of Results")
    m.say("Interpretation explains what the results mean in the real world: good or bad, why it matters and what it "
          "suggests. '37.8%' becomes a finding when you say 'more than one in three online travel agent bookings is "
          "cancelled, about eight times the corporate rate of 4.5%'.")
    hs = W.table("tHotelSeg")
    m.grid(["Sales channel", "Bookings", "Cancelled", "Cancel rate"],
           [[r.Sales_Channel, f"{r.Bookings:,}", f"{r.Cancelled:,}", pc(r.Cancel_Rate)] for r in hs.itertuples()],
           spans=[4, 3, 3, 2], label="Example: Atlantic Pearl Hotel cancellations by channel, 2023-2024")
    m.points(["Compare with something: a target, last year, another group", "Say what it means for the business",
              "Note the limits: small groups are less reliable"], label="How to interpret")
    m.pick("Which channel cancels most often?", list(hs.Sales_Channel), hs.loc[hs.Cancel_Rate.idxmax(), "Sales_Channel"],
           "Highest cancel rate in the grid.", extra="Data: the grid in tutor block 1.3.8 above.")
    m.tf("'37.8%' on its own is a finding.", False, "It becomes a finding when compared and explained.")
    m.yn("Is a result from a very small group less reliable?", "Yes", "Small groups can change a lot by chance.")

    m.sec("1.3.9", "Data Visualisation and Presentation")
    m.say("Data visualisation shows data as charts, tables and dashboards so patterns can be seen quickly. Choose the chart "
          "from the question: the wrong chart hides the message. Charts are built in Week 2.")
    m.grid(["If the question is…", "Use", "Example"],
           [["Compare categories", "Bar / column", "Sales by store"], ["Change over time", "Line", "Monthly occupancy in 2023"],
            ["Part of a whole (few parts)", "Pie or 100% bar", "Payment method share"],
            ["Relationship between two measures", "Scatter", "Attendance vs exam score"],
            ["Spread of values", "Histogram", "Length of stay"]], spans=[4, 3, 5])
    m.warn("Avoid 3D charts, too many colours and pies with more than five slices.")
    charts = ["Bar / column", "Line", "Pie", "Scatter", "Histogram"]
    m.pick("Sales for each of the 12 stores: which chart?", charts, "Bar / column", "Comparing categories.")
    m.pick("Occupancy for each month of 2023: which chart?", charts, "Line", "Change over time.")
    m.pick("Attendance against exam score: which chart?", charts, "Scatter", "Relationship between two measures.")
    m.tf("A pie chart with 12 slices is easy to read.", False, "Keep pies to five slices or fewer.")

    m.sec("1.3.10", "Communicating Findings and Recommendations")
    m.say("Managers are busy. Lead with the answer, back it with two or three numbers, then say what to do next.")
    m.grid(["Part", "Example"],
           [["Headline", "Five of our 12 stores lost money in FY2025."],
            ["Evidence", "Lines discounted above 20% lost ₦47.6m; Furniture margin was only 1.4%."],
            ["Recommendation", "Cap Furniture discounts at 20% (about +₦17.9m a year in our model)."],
            ["Next step", "Pilot the cap in two stores for one quarter and track the margin."]], spans=[3, 9],
           label="A finding in four parts")
    m.grid(["Do", "Avoid"], [["Answer first", "The story of every step"], ["Round: ₦17.9m", "₦17,957,612"],
                             ["One message per chart", "Jargon"], ["State assumptions", "Hiding bad news"]], spans=[6, 6])
    m.mc("What should come FIRST when you present a finding?", ["Every step you took", "The headline answer", "The jargon",
                                                                  "The raw data"], "B", "Lead with the answer.")
    m.pick("Which is better in a presentation: ₦17.9m or the exact ₦17,957,612?", ["₦17.9m", "The exact figure"], "₦17.9m",
           "Round numbers are easier to hear.")
    m.pick("'Pilot the cap in two stores for one quarter' is which part?", ["Headline", "Evidence", "Recommendation",
                                                                            "Next step"], "Next step", "It says what to do next.")

    m.sec("1.3.11", "Accuracy and Data Quality")
    m.say("Data quality is how fit the data is for its purpose. Before trusting any result, check the data: a beautiful "
          "chart built on bad data is still wrong.")
    m.grid(["Dimension", "Question it asks", "Example check"],
           [["Accuracy", "Are the values correct?", "Workbook total = source total (₦733,215,255)"],
            ["Completeness", "Is anything missing?", "Count blanks: 15 empty rows in the dirty file"],
            ["Consistency", "Same thing written the same way?", "One spelling per store name"],
            ["Validity", "Allowed type and range?", "Discount between 0% and 80%"],
            ["Timeliness", "Up to date?", "Data runs to the end of FY2025"],
            ["Uniqueness", "Any duplicates?", "60 duplicate records in the dirty file"]], spans=[3, 4, 5])
    dims = ["Accuracy", "Completeness", "Consistency", "Validity", "Timeliness", "Uniqueness"]
    m.pick("'Is anything missing?' checks which dimension?", dims, "Completeness", "Missing values = completeness.")
    m.pick("'Any duplicates?' checks which dimension?", dims, "Uniqueness", "Duplicates break uniqueness.")
    m.pick("A discount of 150% breaks which dimension?", dims, "Validity", "It is outside the allowed range.")
    m.pick("Two spellings of the same store break which dimension?", dims, "Consistency", "The same thing written two ways.")

    m.sec("1.3.12", "Common Mistakes in Data Analysis")
    m.say("Most wrong answers come from a few avoidable mistakes. Learn them now and check for them every time.")
    m.grid(["Mistake", "Avoid it by"],
           [["Analysing before agreeing the question", "Write a SMART objective first"],
            ["Skipping cleaning", "Check every column for blanks, wrong types and duplicates"],
            ["A wrong join that double-counts", "Check totals against the source (Week 3)"],
            ["Averaging percentages", "Work the rate out again from totals (Module 1.8)"],
            ["Calling a correlation a cause", "Look for other explanations"],
            ["Overwriting the raw data", "Keep raw data on its own sheet; work on a copy"]], spans=[5, 7])
    m.mc("How do you avoid overwriting the raw data?",
         ["Never save", "Keep the raw data on its own sheet and work on a copy", "Delete it after use", "Print it"], "B",
         "Raw data stays untouched; you work on a copy.")
    m.yn("Is it a mistake to start analysing before the question is agreed?", "Yes", "Write a SMART objective first.")
    m.tf("If two numbers rise together, one must cause the other.", False, "Correlation is not proof of cause.")


# ====================================================================== 1.4
def m14(m, k):
    m.sec("1.4.1", "Retail and E-commerce")
    m.say("Retailers track what sells, where, when and at what profit. Online shops also track clicks, baskets, payments "
          "and deliveries.")
    m.points(["Sales and margin by store, category and product", "Target attainment", "Discount effect on profit",
              "Average order value and basket size", "Payment method and delivery success"], label="Key measures")
    pm = W.table("tPayMix")
    m.table(pm, "tPayMix", "SuperMart Online Payment Methods, 2025", fmts={"Orders": "int", "Revenue": "naira", "Share": "pct"},
            label="Example: SuperMart Online orders by payment method")
    m.short("Which payment method has the most orders? Type its name.", pm.Payment_Method[0],
            "Read down the Orders column: the biggest value.", data="tPayMix")
    m.num("How many orders were paid by USSD? Read it from the table.", int(pm.Orders[4]), "Row USSD, column Orders.",
          data="tPayMix")
    m.mc("Which is a retail measure?", ["Bed occupancy", "Average order value", "Pass rate", "Credit score"], "B",
         "Average order value is a shop measure.")

    m.sec("1.4.2", "Education and Universities")
    m.say("Universities use data to track admission, attendance, results and progression, and to support students before "
          "they fail.")
    m.points(["Pass and progression rates", "Attendance and study hours", "At-risk students by faculty",
              "Course and lecturer evaluations"], label="Key measures")
    fa = W.table("tFaculty")
    m.table(fa, "tFaculty", "Kingsway University Faculty Summary, 2024/2025 Semester 1",
            fmts={"Students": "int", "Avg_Score": "dec1", "At_Risk": "int", "At_Risk_Rate": "pct"},
            label="Example: Kingsway University by faculty")
    m.short("Which faculty has the most students? Type its name.", fa.loc[fa.Students.idxmax(), "Faculty"],
            "Read down the Students column: the biggest value.", data="tFaculty")
    m.num("How many Engineering students are at risk? Read it from the table.", int(fa.At_Risk[1]),
          "Row Engineering, column At_Risk.", data="tFaculty")
    m.mc("Which is an education measure?", ["Pass rate", "Delivered rate", "Room rate", "Ore grade"], "A",
         "Pass rate belongs to schools and universities.")

    m.sec("1.4.3", "Healthcare and Hospitals")
    m.say("Hospitals analyse admissions, beds, length of stay, readmissions and billing to improve care and use scarce beds "
          "well.")
    m.grid(["Measure", "Meaning"],
           [["Bed occupancy", "Share of beds in use"], ["Average length of stay (ALOS)", "Average days a patient stays"],
            ["30-day readmission rate", "Share of patients who come back within 30 days"],
            ["Billing and HMO claims", "Money billed and claimed from health insurers"]], spans=[4, 8], label="Key measures")
    dp = W.table("tDept23")
    m.table(dp[["Department", "Admissions", "Avg_LOS", "Readmission_Rate"]], "tDept23",
            "Mercyland Hospital Department Summary, 2023",
            fmts={"Admissions": "int", "Avg_LOS": "dec1", "Readmission_Rate": "pct"},
            label="Example: Mercyland Specialist Hospital by department, 2023")
    m.short("Which department has the most admissions? Type its name.", dp.loc[dp.Admissions.idxmax(), "Department"],
            "Read down the Admissions column.", data="tDept23")
    m.short("Which department has the highest readmission rate?", dp.loc[dp.Readmission_Rate.idxmax(), "Department"],
            "Read down the Readmission_Rate column.", data="tDept23")
    m.pick("'The average number of days a patient stays' is ...", ["Bed occupancy", "ALOS", "Readmission rate"], "ALOS",
           "ALOS = average length of stay.")

    m.sec("1.4.4", "Banking and Finance")
    m.say("Banks hold huge numbers of transactions. Analytics protects money and decides who gets credit. A fraud system is "
          "like a security guard who knows your habits: a ₦900,000 card payment at 3 am in another country looks wrong at "
          "once.")
    m.grid(["Use", "What the data does"],
           [["Fraud detection", "Flags transactions that do not match a customer's normal pattern"],
            ["Credit scoring", "Estimates how likely a borrower is to repay"],
            ["Customer churn", "Finds customers likely to move to another bank"],
            ["Branch and ATM planning", "Uses transaction volumes to place cash and staff"]], spans=[4, 8])
    uses = ["Fraud detection", "Credit scoring", "Customer churn", "Branch and ATM planning"]
    m.pick("A bank checks how likely a borrower is to repay. Which use?", uses, "Credit scoring", "Repayment = credit.")
    m.pick("A bank flags a strange 3 am payment abroad. Which use?", uses, "Fraud detection", "Unusual pattern = fraud check.")
    m.pick("A bank finds customers who may leave. Which use?", uses, "Customer churn", "Leaving customers = churn.")

    m.sec("1.4.5", "Government and Public Administration")
    m.say("Governments use data to plan services, set budgets and measure results for millions of people. Public data is "
          "about real people: protect privacy and publish only what cannot identify anyone.")
    m.grid(["Area", "Example question"],
           [["Population and planning", "Where are new schools and clinics needed?"],
            ["Economy", "How are prices (inflation) and jobs changing?"], ["Revenue", "Which taxpayers are under-declaring?"],
            ["Public health", "Where is a disease outbreak spreading?"], ["Transport", "Which roads need repair first?"]],
           spans=[4, 8])
    areas = ["Population and planning", "Economy", "Revenue", "Public health", "Transport"]
    m.pick("'Which roads need repair first?' Which area?", areas, "Transport", "Roads = transport.")
    m.pick("'Where is a disease outbreak spreading?' Which area?", areas, "Public health", "Disease = public health.")
    m.yn("Should a government publish data that can identify individual people?", "No", "Protect privacy.")

    m.sec("1.4.6", "Marketing and Customer Management")
    m.say("Marketing analytics finds out which customers and channels bring the most value, and which cost more than they "
          "return.")
    m.points(["Customer segments", "Conversion and cancellation rates by channel", "Campaign return",
              "Repeat customers and loyalty"], label="Key measures")
    hs = W.table("tHotelSeg")
    m.table(hs, "tHotelSeg", "Atlantic Pearl Hotel Bookings by Channel, 2023-2024",
            fmts={"Bookings": "int", "Cancelled": "int", "Cancel_Rate": "pct"},
            label="Example: Atlantic Pearl Hotel bookings by sales channel")
    m.short("Which channel has the lowest cancel rate? Type its name.", hs.loc[hs.Cancel_Rate.idxmin(), "Sales_Channel"],
            "Read down Cancel_Rate: the smallest value.", data="tHotelSeg")
    m.num("How many Corporate bookings were cancelled?", int(hs.Cancelled[2]), "Row Corporate, column Cancelled.",
          data="tHotelSeg")
    m.tf("Corporate bookings cancel far less often than online travel agent bookings.", True,
         "4.5% against 37.8%.", data="tHotelSeg")

    m.sec("1.4.7", "Human Resources (People Analytics)")
    m.say("People analytics uses workforce data to improve decisions about hiring, pay, performance, keeping staff and "
          "wellbeing. Salary data is sensitive: report groups, never named individuals.")
    se = W.table("tSeniority")
    m.table(se, "tSeniority", "ETEH Talent Salary Survey by Seniority",
            fmts={"People": "int", "Median_Salary": "naira", "Avg_Experience": "dec1"},
            label="Example: ETEH Talent Salary Survey (1,781 professionals) by seniority")
    m.say("Median salary is the middle salary when all salaries are put in order (Week 4 explains it). Here it simply "
          "shows that pay rises with seniority.")
    m.num("What is the median salary of Senior staff? Type the number only.", float(se.Median_Salary[2]),
          "Row Senior, column Median_Salary.", fmt="naira", data="tSeniority")
    m.short("Which seniority level has the fewest people?", se.loc[se.People.idxmin(), "Seniority"],
            "Read down People: the smallest value.", data="tSeniority")
    m.yn("Should an HR report show the salary of a named person?", "No", "Report groups, never named individuals.")

    m.sec("1.4.8", "Logistics and Transportation")
    m.say("Logistics analytics makes sure goods arrive on time at the lowest cost: routes, couriers, stock and delivery "
          "success.")
    co = W.table("tCouriers")
    m.table(co, "tCouriers", "SuperMart Online Courier Performance, 2025",
            fmts={"Deliveries": "int", "Delivered": "int", "Delivered_Rate": "pct"},
            label="Example: SuperMart Online deliveries by courier")
    m.short("Which courier has the highest delivered rate?", co.loc[co.Delivered_Rate.idxmax(), "Courier"],
            "Read down Delivered_Rate: the biggest value.", data="tCouriers")
    m.num("How many deliveries did Gokada make?", int(co.Deliveries[0]), "Row Gokada, column Deliveries.", data="tCouriers")
    m.tf("One courier is far better than all the others.", False, "All delivered rates sit between 78% and 81%.",
         data="tCouriers")

    m.sec("1.4.9", "Geology, Mining and Natural Resources")
    m.say("Mining and oil companies collect huge amounts of sensor, drilling and production data. Analytics finds "
          "resources, controls cost and keeps people safe. Exploration is like looking for a lost ring in a field: every "
          "test hole tells you where to dig next.")
    m.grid(["Use", "What the data does"],
           [["Exploration", "Combines drill-hole samples and maps to estimate where ore or oil lies"],
            ["Grade control", "Tracks the quality of ore mined each day against the plan"],
            ["Equipment maintenance", "Uses sensor readings to service machines before they break down"],
            ["Safety and environment", "Monitors incidents, gas levels and water quality"],
            ["Production reporting", "Tonnes or barrels produced against target"]], spans=[4, 8])
    uses = ["Exploration", "Grade control", "Equipment maintenance", "Safety and environment", "Production reporting"]
    m.pick("Servicing a machine before it breaks, using sensor readings. Which use?", uses, "Equipment maintenance",
           "Sensors warn before breakdowns.")
    m.pick("Estimating where oil lies from drill-hole samples. Which use?", uses, "Exploration", "Finding resources.")
    m.pick("Barrels produced compared with target. Which use?", uses, "Production reporting", "Output against target.")

    m.sec("1.4.10", "Real-World Data-Driven Decisions")
    m.say("In every case below, data replaced a guess with evidence and pointed to a specific action.")
    m.grid(["Organisation", "Evidence", "Decision"],
           [["SuperMart Retail", "Lines discounted above 20% lost ₦47.6m in FY2025", "Cap Furniture discounts at 20%"],
            ["Kingsway University", "1,591 students flagged at risk", "Target tutoring at flagged students"],
            ["Mercyland Hospital", "Occupancy 95% or more on 63 days in 2023", "Plan surge staffing for peak months"],
            ["Atlantic Pearl Hotel", "37.8% of online agency bookings cancelled", "Require deposits on agency bookings"],
            ["SuperMart Online", "Paystack and Flutterwave: 52.5% of orders", "Keep both gateways reliable at checkout"]],
           spans=[3, 5, 4])
    m.mc("What did Atlantic Pearl decide from its cancellation evidence?",
         ["Close the hotel", "Require deposits on agency bookings", "Stop corporate bookings", "Lower room rates"], "B",
         "High agency cancellations › ask for deposits.", extra="Data: the grid in tutor block 1.4.10 above.")
    m.short("Which organisation planned surge staffing for peak months?", "Mercyland Hospital",
            "Row with occupancy evidence.", alts=("Mercyland", "Mercyland Specialist Hospital"),
            extra="Data: the grid in tutor block 1.4.10 above.")
    m.open("Pick one row of the grid and explain, in your own words, how the evidence led to the decision.",
           "For example: Kingsway found 1,591 students at risk, so tutoring is offered to those students first instead of "
           "to everyone, which uses limited tutor time where it helps most.")
