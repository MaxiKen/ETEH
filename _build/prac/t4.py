"""Week 4 concept / about / link text, merged into w4.MODULES by pkit.apply_text."""

T41 = {
    "4.1.1": dict(
        concept=("Descriptive statistics", "a few numbers that describe a column: its centre (mean, median), its spread "
                 "(range, IQR, SD) and its shape."),
        about="30 rental listings (tRent) in five cities: area, type, bedrooms and annual rent. Every 4.1 topic uses it.",
        link="Thirty rents are hard to read; 4.1.2-4.1.11 turn them into a handful of numbers a landlord or tenant can "
             "use."),
    "4.1.2": dict(
        concept=("Mean", "the total divided by the count: the 'average'."),
        link="The mean rent is {a0}. A few very expensive homes pull it up, so it may not be what a typical tenant "
             "pays (see 4.1.3)."),
    "4.1.3": dict(
        concept=("Median", "the middle value when sorted; extremes do not move it."),
        link="Median {a0}, which is {a1} below the mean. When the mean is above the median, a few high values are "
             "pulling it up: report the median as the typical rent."),
    "4.1.4": dict(
        concept=("Mode", "the most frequent value; best for categories and counts, not prices."),
        link="{a0}-bedroom homes are the most common ({a1} of 30 listings). Every rent is different, so the mode of "
             "rent would tell us nothing."),
    "4.1.5": dict(
        concept=[("Range", "max − min: depends on just the two extremes."),
                 ("IQR", "Q3 − Q1: the width of the middle half.")],
        link="Range {a0} but IQR only {a1}. One very expensive listing stretches the range; the IQR describes "
             "the normal spread."),
    "4.1.6": dict(
        concept=[("Standard deviation (SD)", "the typical distance of a value from the mean."),
                 ("Variance", "SD squared, in squared units, so hard to read.")],
        link="A typical rent is about {a0} away from the mean. STDEV.S is used because 30 listings are a sample of all "
             "rentals; STDEV.P ({a1}) is only for a whole population."),
    "4.1.7": dict(
        concept=("Coefficient of variation (CV)", "SD ÷ mean: spread as a % of the average, so areas with different "
                 "price levels can be compared."),
        about="Mean and SD of rent for the areas with 5 or more listings.",
        link="Bodija's CV is {a0} and Lekki Phase 1's is {a1}: Lekki prices are more spread out relative to their own "
             "level, even though the naira SDs are not comparable directly."),
    "4.1.8": dict(
        concept=[("Quartiles", "Q1, Q2 (median) and Q3 split sorted data into four equal parts."),
                 ("Percentile", "P90 = 90% of values are at or below it.")],
        link="Half of the listings lie between {a0} and {a1}; only the top 10% cost more than {a2}. Percentiles "
             "answer 'is this rent high?'"),
    "4.1.9": dict(
        concept=("Outlier (1.5 × IQR rule)", "a value above Q3 + 1.5 × IQR or below Q1 − 1.5 × IQR."),
        link="The upper fence is {a0} and {a1} listing (L215) sits above it. An outlier is something to CHECK, not "
             "to delete: it may be a real luxury home."),
    "4.1.10": dict(
        concept=("Analysis ToolPak", "a free Excel add-in that produces statistical tables in one step."),
        link="Once ticked, Data Analysis stays on the Data tab for every workbook; 4.1.11, 4.3.4 and 4.4.2 use it."),
    "4.1.11": dict(
        concept=("Descriptive Statistics output", "a ToolPak table with mean, standard error, median, mode, SD, range, "
                 "count and more."),
        link="Standard error = {a0}. The ToolPak's numbers match the formulas in 4.1.2-4.1.6, so you can trust and "
             "explain the one-click table."),
    "4.1.12": dict(
        concept=("Honest reporting", "choose the summary that fits the shape and say what was left out."),
        about="A weak sentence and an honest one about the same rents.",
        link="Because the rents are skewed and have an outlier (4.1.3, 4.1.9), the honest report uses the median and "
             "IQR and names the outlier."),
}

T42 = {
    "4.2.1": dict(
        concept=("Distribution", "how often each value or band of values occurs."),
        about="Total marks of 50 Kingsway students (tScores). Every 4.2 topic except 4.2.4 uses it.",
        link="{a0} students scored in the 60s. Counting per band is the first step to seeing the shape of the "
             "results."),
    "4.2.2": dict(
        concept=("Normal distribution", "a symmetric bell shape; about 68% of values lie within 1 SD of the mean and "
                 "95% within 2 SD."),
        link="A normal curve predicts {a0} of students below 75; the actual share is {a1}. They are close, so the "
             "normal model is a fair description of these marks."),
    "4.2.3": dict(
        concept=("Histogram", "a column chart of counts per band (bin), with no gaps between bars."),
        about="Five mark bands with their lower and upper limits.",
        link="{a0} students scored in the 50s. The bars (4, 15, 15, 15, 1) show most students in the middle and very "
             "few at the extremes."),
    "4.2.4": dict(
        concept=("Pareto (80/20)", "sort largest first and add a cumulative %; a few items usually make most of the "
                 "total."),
        about="Sales of 12 products, largest first.",
        link="The top 2 products bring {a0} of sales and the top 3 {a1}. Managers should protect the stock of the few "
             "products that carry the business."),
    "4.2.5": dict(
        concept=[("Percentile rank", "the share of values below a given value."),
                 ("Banding", "turning a number into a label (e.g. with IFS).")],
        link="A score of 70 beats {a0} of the class, which puts this student in the '{a1}' band. Rank and band are "
             "easier to explain to a student than a raw score."),
    "4.2.6": dict(
        concept=("Z-score", "(value − mean) ÷ SD: how many SDs a value is from the mean; |z| > 2 is unusual."),
        link="The top student is {a0:dec2} SD above the mean; the lowest has z = {a2:dec2}, more than 2 SD below, which is unusual and "
             "worth a follow-up. Z-scores put different subjects on one scale."),
    "4.2.7": dict(
        concept=("Choosing a summary", "the shape decides which centre and spread to report."),
        about="Three shapes, the centre and spread to use, and the chart.",
        link="Rents (4.1) are skewed → median and IQR; marks (4.2) are close to normal → mean and SD."),
}

T43 = {
    "4.3.1": dict(
        concept=("Correlation (r)", "a number from −1 to +1 for how closely two numbers move together in a straight "
                 "line. 0 = no straight-line link."),
        link="+0.9 = strong rise together, −0.9 = one rises as the other falls. 4.3.2 measures it on real deliveries."),
    "4.3.2": dict(
        concept=("Pearson correlation", "=CORREL(x, y) measures the straight-line link between two columns."),
        about="39 courier deliveries (tDeliv) in four cities: distance, minutes, fee and customer rating. 4.3 and 4.4 "
              "use it.",
        link="Km vs minutes r = {a0:dec2}: strong, longer trips take longer. Km vs rating r = {a1:dec2}: almost no "
             "link, distance does not drive satisfaction."),
    "4.3.3": dict(
        concept=("Correlation matrix", "every pair of variables in one grid; the diagonal is always 1."),
        link="Minutes vs rating is only {a0:dec2}, and Km vs fee is exactly {a1:dec0} because the fee is priced by "
             "distance. A matrix shows all these links at once."),
    "4.3.4": dict(
        concept=("ToolPak Correlation", "builds the whole matrix from a selected range in one step."),
        link="The ToolPak triangle repeats the CORREL values from 4.3.2-4.3.3, so the matrix can be checked cell by "
             "cell."),
    "4.3.5": dict(
        concept=("Scatterplot first", "always look at the picture: one extreme point can hide or create a "
                 "correlation."),
        about="40 farms: fertiliser used (kg) and yield (tonnes). The last farm, F115, reported 59.5 tonnes.",
        link="With F115, r = {a0:dec2}; without it, r = {a1:dec2}. One probable typing error hid part of the "
             "fertiliser-yield link, which only the scatter chart reveals."),
    "4.3.6": dict(
        concept=("Correlation is not causation", "two things moving together does not prove one causes the other."),
        about="Kano, 12 months (tHeat): maximum temperature, fans sold and cold drinks sold.",
        link="Fans and cold drinks correlate at r = {a0:dec2}, yet selling more fans will not sell more drinks. "
             "4.3.7 shows the real cause."),
    "4.3.7": dict(
        concept=("Confounding variable", "a third factor that drives both variables and creates the correlation."),
        link="Temperature correlates {a0:dec2} with fans and {a1:dec2} with cold drinks: heat drives both, so the "
             "fans-drinks link in 4.3.6 is explained by the confounder."),
    "4.3.8": dict(
        concept=("Reporting correlation", "give r, n and the picture, and say 'linked with', not 'causes'."),
        about="A weak sentence and a responsible one about the deliveries.",
        link="The responsible sentence keeps the 4.3.2 result but admits other causes (4.3.7)."),
}

T44 = {
    "4.4.1": dict(
        concept=("Linear regression", "the best straight line y = a + b·x, used to predict y from x."),
        about="Km and minutes copied from tDeliv (4.3.2) for the chart.",
        link="The line through the points is the model that 4.4.2-4.4.6 measure, test and use."),
    "4.4.2": dict(
        concept=("Simple linear regression", "one x (km) predicts one y (minutes)."),
        link="Slope {a0:dec2} and intercept {a1:dec2}, the same as the ToolPak's coefficients."),
    "4.4.3": dict(
        concept=[("Slope (b)", "the change in y for one more unit of x."),
                 ("Intercept (a)", "y when x is 0.")],
        link="Minutes = {a1:dec1} + {a0:dec2} × km: each extra km adds about {a0:dec1} minutes, and about {a1:dec0} "
             "minutes is fixed (pick-up, parking, hand-over)."),
    "4.4.4": dict(
        concept=("R-squared", "the share of the variation in y explained by x (0 to 1); equals r² in simple "
                 "regression."),
        link="R² = {a0:dec2}: distance explains about {a0:pct0} of the differences in delivery time; the rest is "
             "traffic, waiting and other factors."),
    "4.4.5": dict(
        concept=("Prediction", "put a new x into the equation (or FORECAST.LINEAR)."),
        link="An 8 km delivery should take about {a0:dec0} minutes; both methods agree, so this is the time to "
             "promise the customer."),
    "4.4.6": dict(
        concept=("Extrapolation", "predicting outside the range of the data; the line may not hold there."),
        link="300 km gives {a0:dec0} minutes, which is meaningless: the data only covers {a1}. Predict only inside "
             "the range you have."),
    "4.4.7": dict(
        concept=("Reporting regression", "equation, R², n and the valid range in one sentence."),
        about="One honest report line.",
        link="This line carries every result from 4.4.2-4.4.6, so a reader can judge how far to trust a prediction."),
}

T45 = {
    "4.5.1": dict(
        concept=("Time series", "values recorded in time order at equal steps (days, months, years)."),
        about="SuperMart monthly sales (tMonthly), ₦ millions, Jan 2023 to Dec 2025 (36 months). Every 4.5 topic "
              "except 4.5.6 uses it.",
        link="The line rises steadily with a spike every December: the two patterns 4.5.2 and 4.5.3 measure."),
    "4.5.2": dict(
        concept=("Trend", "the long-run direction of a series."),
        link="Sales rise about ₦{a0:dec2}m every month on average: the business is growing."),
    "4.5.3": dict(
        concept=("Seasonality", "a pattern that repeats at the same time every year."),
        link="December averages ₦{a0:dec1}m against ₦{a1:dec1}m for other months. Stock and staff must be planned "
             "for the December peak."),
    "4.5.4": dict(
        concept=("Moving average", "the average of the last few periods; it smooths out noise."),
        link="The 3-month average moves from ₦{a0:dec1}m (Mar 2023) to ₦{a1:dec1}m (Dec 2025): the trend shows "
             "clearly without the month-to-month noise."),
    "4.5.5": dict(
        concept=("FORECAST.ETS", "exponential smoothing that handles both trend and seasonality."),
        link="A straight line predicts ₦{a1:dec1}m for January 2026. ETS also reads the season, so it is better for "
             "a series with a December spike."),
    "4.5.6": dict(
        concept=[("MAE", "mean absolute error: the average size of a forecast miss."),
                 ("MAPE", "mean absolute % error: the miss as a % of actual.")],
        about="The last 6 months: actual sales and a straight-line forecast built on the first 30 months.",
        link="The forecast misses by ₦{a0:dec2}m on average, about {a1} of actual. Accuracy measures let you "
             "compare forecasting methods with numbers, not opinions."),
    "4.5.7": dict(
        concept=("Confidence band", "the range the actual value is likely to fall in; it widens further ahead."),
        link="A forecast is a range, not one number: the band shows how uncertain the later months are."),
    "4.5.8": dict(
        concept=("Forecast assumptions", "a forecast assumes the past pattern continues."),
        about="Three assumptions and when each breaks.",
        link="When a shock hits (a strike, a price change), throw away the old forecast and rebuild."),
    "4.5.9": dict(
        concept=("Choosing a method", "match the method to what the series looks like."),
        about="Three series types and the method for each.",
        link="tMonthly has trend and seasonality, so it calls for FORECAST.ETS (4.5.5)."),
}

T46 = {
    "4.6.1": dict(
        concept=("What-if analysis", "change an input and watch the output change."),
        about="Mama Tee's Bakery, one month of bread: price, cost per loaf, units sold and fixed costs. 4.6 uses these "
              "inputs.",
        link="Profit = {a0}. Every tool in 4.6 changes one of these four inputs to see what happens to profit."),
    "4.6.2": dict(
        concept=("Goal Seek", "finds the input value that makes a formula hit a target."),
        about="The same bakery inputs.",
        link="Goal Seek sets Units to about 1,445 loaves for profit = 0, matching the break-even check "
             "({a1:dec1}). Below that, the bakery loses money."),
    "4.6.3": dict(
        concept=("Goal Seek limits", "one input, one target, one answer, and it overwrites the input."),
        link="For many inputs or many answers at once, use Data Tables (4.6.4) or Scenario Manager (4.6.7)."),
    "4.6.4": dict(
        concept=("One-variable data table", "the output for a list of values of ONE input."),
        about="The same bakery inputs; the prices go in column G.",
        link="One column shows profit at every price, so the owner sees how much each ₦100 on the price is worth."),
    "4.6.5": dict(
        concept=("Two-variable data table", "the output for every combination of TWO inputs."),
        about="The same bakery inputs; prices down the side, units across the top.",
        link="The grid shows profit for every price × units pair, which 4.6.6 reads."),
    "4.6.6": dict(
        concept=("Sensitivity table", "a what-if grid read to see where results change sign and which input matters "
                 "most."),
        about="The finished two-variable table: profit for 5 prices × 3 unit levels.",
        link="{a0} combinations lose money; the best is {a1}. Low price with low volume is the danger zone."),
    "4.6.7": dict(
        concept=("Scenario Manager", "saves named sets of inputs (Worst, Base, Best) to switch between."),
        about="The same bakery inputs.",
        link="One click swaps all inputs together, so a manager can compare whole stories, not single numbers."),
    "4.6.8": dict(
        concept=("Scenario summary", "a report with every scenario's inputs and results side by side."),
        about="The same bakery inputs.",
        link="Worst −₦110,000, Base ₦430,000, Best ₦1,090,000: the range of outcomes the owner must be ready for."),
    "4.6.9": dict(
        concept=("Documenting what-if", "record inputs, scenarios, the date and who ran it beside the model."),
        about="Four items and an example of each.",
        link="Without the note, nobody can repeat or trust the 4.6.8 numbers next month."),
}

T47 = {
    "4.7.1": dict(
        concept=("Data storytelling", "turning results into what happened, why it matters and what to do."),
        link="A table shows numbers; a story gets a decision. 4.7 builds one story from SuperMart's Q1-Q2 sales."),
    "4.7.2": dict(
        concept=("Three-act narrative", "setup (context) → conflict (the problem) → resolution (the recommendation)."),
        about="The three acts with an example of each.",
        link="The same structure works for a slide deck, a report or a 2-minute verbal update."),
    "4.7.3": dict(
        concept=("Headline message", "one sentence a busy manager will remember."),
        about="SuperMart sales by zone, Q1 vs Q2 2025. 4.7.6-4.7.8 chart it.",
        link="Overall sales grew {a0}, but South-South changed by {a1}. The headline is the exception: 'Sales up "
             "{a0:pct0}, but South-South collapsed'."),
    "4.7.4": dict(
        concept=("Message hierarchy", "headline first, then 2-3 supporting points, then detail."),
        about="The four levels with text from 4.7.3.",
        link="A reader who stops after one line still gets the main point."),
    "4.7.5": dict(
        concept=("Audience", "each audience needs different evidence for the same story."),
        about="Three audiences and what to show each.",
        link="Same data, three depths: the CEO needs the decision, the analyst needs the table."),
    "4.7.6": dict(
        concept=("Finding title", "the chart title states what the chart proves."),
        about="The zone table from 4.7.3.",
        link="The title 'South-South is the only zone that fell in Q2' says the message before the reader studies "
             "the bars."),
    "4.7.7": dict(
        concept=("Annotation / callout", "a label or shape that points at the one data point that matters."),
        link="A callout on South-South puts the eye on the problem straight away."),
    "4.7.8": dict(
        concept=("Misleading axis", "a value axis that does not start at 0 exaggerates differences."),
        link="Starting at 0 keeps bar lengths proportional to the numbers, which keeps the story honest."),
    "4.7.9": dict(
        concept=("Written narrative", "each paragraph = point + evidence + so-what."),
        about="One paragraph split into its three parts.",
        link="The evidence sentence uses the 4.7.3 numbers; the so-what turns them into a reason to act."),
}

T48 = {
    "4.8.1": dict(
        concept=("Report structure", "title → executive summary → findings → recommendations → appendix."),
        about="The sections and their usual length.",
        link="Most readers stop after the summary, so it carries the answer."),
    "4.8.2": dict(
        concept=("Executive summary", "the answer first, in 3-5 sentences with the key numbers."),
        about="SuperMart sales by zone, Q1 vs Q2 2025 (tZoneQ). 4.8.4 and 4.8.8 use it.",
        link="A formula writes the sentence: '{a0}' It updates if the data changes, so the summary never goes "
             "stale."),
    "4.8.3": dict(
        concept=("White space", "margins, short paragraphs and one idea per block."),
        link="Space around a number makes it stand out; crowded pages get skimmed and missed."),
    "4.8.4": dict(
        concept=("Report table design", "numbers right-aligned with separators, light borders, bold totals."),
        about="The same zone table.",
        link="The bold total ({a0}) is the number the reader looks for; clean formatting makes it easy to find."),
    "4.8.5": dict(
        concept=("Page setup", "print area, orientation, fit to width, repeated header row."),
        link="A table that prints on one width with headers on every page can be read on paper."),
    "4.8.6": dict(
        concept=("PDF export", "fixes the layout so it looks the same on every device."),
        link="Send the PDF to readers and keep the .xlsx for analysts."),
    "4.8.7": dict(
        concept=("Version control", "file names carry the date and version; never 'final_final2'."),
        about="A bad and a good file name.",
        link="The formula builds '{a0}': anyone can tell which file is newest without opening it."),
    "4.8.8": dict(
        concept=("Review checklist", "totals tie, spelling and accessibility are checked before sending."),
        link="Table total = headline figure: {a0}. A report whose numbers do not tie should not go out."),
}

T49 = {
    "4.9.1": dict(
        concept=("Presentation structure", "title → headline → 3 findings → recommendation → questions."),
        link="The audience hears the answer in the first minute and the reasons after."),
    "4.9.2": dict(
        concept=("One message per slide", "the slide title is the message; the chart proves it."),
        about="Two weak titles and their one-message versions.",
        link="Reading only the titles in order should tell the whole story."),
    "4.9.3": dict(
        concept=("Charts for projection", "big fonts (14+), few bars, high contrast, no gridlines."),
        about="The Q1-Q2 zone sales.",
        link="Something readable on a laptop can be unreadable from the back of a room; design for the back row."),
    "4.9.4": dict(
        concept=("Text density", "about 30 words per slide at most; say the rest aloud."),
        about="One slide's text.",
        link="This slide has {a0:dec0} words: short enough that people listen instead of read."),
    "4.9.5": dict(
        concept=("Slide master", "sets fonts, colours and title position once for every slide."),
        link="A consistent look lets the audience focus on content instead of changing styles."),
    "4.9.6": dict(
        concept=("Tables on slides", "at most about 5 rows × 4 columns, with the key row highlighted."),
        about="The zone table, small enough for a slide.",
        link="Highlighting South-South links the table to the headline from 4.7.3."),
    "4.9.7": dict(
        concept=("Handling questions", "pause, repeat, answer briefly, point to the appendix."),
        about="Two likely questions with prepared answers.",
        link="Preparing answers in advance turns hard questions into proof that the analysis is solid."),
    "4.9.8": dict(
        concept=("Timing", "about 1-2 minutes per slide."),
        about="Number of slides and minutes per slide.",
        link="This deck runs {a0:dec0} minutes; a 10-minute slot fits only {a1:dec0} slides, so cut, don't rush."),
    "4.9.9": dict(
        concept=("Robust deck", "alt text, contrast, embedded fonts and a PDF backup."),
        link="If the projector laptop lacks your fonts or file, the PDF backup still works."),
    "4.9.10": dict(
        concept=("Delivery", "start with the answer, look at the room, end with the decision you need."),
        link="Ending with a clear ask ('approve a South-South review') turns the talk into action."),
}

T410 = {
    "4.10.1": dict(
        concept=("Auditing", "checking a workbook's formulas and inputs before it is shared."),
        link="One wrong reference can change a decision; the 4.10 tools find it before anyone else does."),
    "4.10.2": dict(
        concept=[("Precedents", "the cells a formula uses."), ("Dependents", "the formulas that use a cell.")],
        about="The bakery inputs from 4.6, laid out down one column.",
        link="Profit {a0}: the arrows confirm it reads all four inputs and nothing else."),
    "4.10.3": dict(
        concept=[("Show Formulas", "Ctrl+` displays every formula instead of its result."),
                 ("Evaluate Formula", "steps through one formula calculation by calculation.")],
        about="The same bakery inputs.",
        link="Margin per loaf = {a0}; Evaluate Formula shows 1200 − 750 → 450, so you can see exactly where a "
             "number comes from."),
    "4.10.4": dict(
        concept=[("Error checking", "green triangles flag suspicious cells, e.g. numbers stored as text."),
                 ("Watch Window", "keeps key cells in view while you work elsewhere.")],
        about="Six months of diesel spend; March was typed as text.",
        link="SUM gives {a0} but the true total is {a1}: SUM silently skipped the text value. The green triangle "
             "warned about it."),
    "4.10.5": dict(
        concept=("Protection", "unlock the input cells, then protect the sheet so formulas cannot be overwritten."),
        about="The same bakery inputs.",
        link="Users can still change prices and units, but no one can type over the Profit formula by accident."),
    "4.10.6": dict(
        concept=("Macro", "a recorded set of steps replayed with one click; saved in .xlsm."),
        about="The zone table to format.",
        link="Formatting that took a minute now takes one click, every time, the same way."),
    "4.10.7": dict(
        concept=("Documenting automation", "what each macro does, who made it and when."),
        about="One log line for the FormatTable macro.",
        link="Without the log, the next analyst cannot tell what the macro changes or whether it is safe to run."),
}

T411 = {
    "4.11.1": dict(
        concept=("AI co-pilot", "a tool that drafts formulas, SQL and text; it cannot see your data, guarantee "
                 "correctness or take responsibility."),
        link="Treat AI output as a draft from a fast but careless assistant: useful, and always checked."),
    "4.11.2": dict(
        concept=("Prompt structure", "role + context + task + format + constraints."),
        about="One prompt broken into its five parts.",
        link="Each part removes a guess the AI would otherwise make."),
    "4.11.3": dict(
        concept=("Schema prompt", "describe table names, columns and types; never paste real records."),
        about="A schema description you can safely paste.",
        link="The AI gets enough to write correct SQL or formulas without seeing anyone's data."),
    "4.11.4": dict(
        concept=("Testing AI formulas", "try the formula where you can check the answer by hand."),
        about="40 orders with date, store and sales.",
        link="The AI's SUMIFS gives {a0}; adding the two March Ogui orders by hand gives {a1}. They match, so the "
             "formula can be trusted on the rest."),
    "4.11.5": dict(
        concept=("Generating SQL", "give the schema, run the SQL on a copy, compare one number with Excel."),
        about="The SQL the AI returned.",
        link="When one store's total matches in SQL and Excel, the query is checked against something you know."),
    "4.11.6": dict(
        concept=("Explaining formulas", "ask the AI to explain step by step, then confirm with Evaluate Formula."),
        about="A prompt with a formula to explain.",
        link="The AI explains; Evaluate Formula (4.10.3) proves the explanation is right."),
    "4.11.7": dict(
        concept=("AI for narrative", "give it your numbers, ask for a short summary, check every number it writes."),
        about="A prompt that supplies the numbers.",
        link="Supplying the numbers stops the AI inventing them; checking stops it changing them."),
    "4.11.8": dict(
        concept=("Prohibited use", "never paste names, phone numbers, patient or student records, salaries or "
                 "passwords into a public AI tool."),
        about="What is allowed and what is not.",
        link="Once pasted, data may be stored outside your control; this is a legal issue, not just a good habit "
             "(4.13)."),
    "4.11.9": dict(
        concept=("AI limitations", "it can invent functions, columns and numbers and sound sure while wrong."),
        about="Four limitations with examples.",
        link="Every limitation here is why 4.12 builds a verification routine."),
    "4.11.10": dict(
        concept=("AI-assisted workflow", "draft with AI → test on known data → control total → document."),
        about="The steps and who does each.",
        link="AI does the drafting; every checking step stays with the analyst."),
}

T412 = {
    "4.12.1": dict(
        concept=("Hallucination", "confident AI output that is false: a made-up number, function or source."),
        link="It looks exactly like a correct answer, so only checking catches it."),
    "4.12.2": dict(
        concept=("Verification protocol", "recalculate, reconcile, re-read."),
        about="Sales for 8 stores; the AI claims the total is ₦18,046,900.",
        link="The real total is {a0}, a gap of {a1}, which equals Garki's sales: the AI skipped the last row. "
             "Recalculating caught it in one formula."),
    "4.12.3": dict(
        concept=("Control total", "every transformed table must still add up to the source total."),
        about="The source sales by store, and the AI's zone summary of it.",
        link="Source {a0}, summary {a1}: they do not tie ({a2}). The missing ₦1,155,800 is South-South, dropped "
             "by the AI."),
    "4.12.4": dict(
        concept=("Plausible but wrong", "output that looks reasonable but is built on a wrong assumption."),
        about="The same 8 stores, with Ogui's sales missing (blank).",
        link="The correct average is {a0}; the AI's is {a1} because it counted the blank as 0. Both look like "
             "sensible numbers, so only checking the method reveals the error."),
    "4.12.5": dict(
        concept=("Provenance / audit trail", "a log of prompt, tool, date, use and checker."),
        about="One audit-log row.",
        link="Anyone reviewing the work can see where AI was used and how it was checked."),
    "4.12.6": dict(
        concept=("Discarding output", "throw it away if it fails a control total, uses functions you lack, or you "
                 "cannot explain it."),
        link="Fixing an answer you do not understand is riskier than starting again."),
    "4.12.7": dict(
        concept=("Sign-off", "the analyst, not the AI, is responsible for the result."),
        link="'The AI said so' is never a defence; your name goes on the report."),
    "4.12.8": dict(
        concept=("Verification checklist", "every check ticked before the work is shared."),
        about="Five checks with a Done? column.",
        link="{a0:dec0} checks are still open, so this analysis is not ready to share."),
}

T413 = {
    "4.13.1": dict(
        concept=("Data ethics", "handling people's data fairly, safely and lawfully (Nigeria Data Protection Act "
                 "2023)."),
        link="Every dataset in this bootcamp stands for real people; 4.13 shows how to protect them."),
    "4.13.2": dict(
        concept=("Personal data (PII)", "anything that identifies a person: name, phone, email, address, ID number."),
        about="30 fictional patients (tPatients); the identifying columns are tinted red. 4.13 uses it.",
        link="PatientID, Name and Phone each point to one person, so the whole table is personal data."),
    "4.13.3": dict(
        concept=("Health data (PHI)", "health information linked to a person; extra-sensitive."),
        link="A diagnosis next to a name is PHI; the same diagnosis in a count by ward is not."),
    "4.13.4": dict(
        concept=("Data minimisation", "keep only the columns the question needs."),
        link="'Cases by ward' needs Ward and Diagnosis only; deleting the rest removes the risk with no loss of "
             "answer."),
    "4.13.5": dict(
        concept=[("Masking", "hiding part of a value."),
                 ("Aggregation", "publishing counts instead of rows, hiding counts under 5.")],
        link="Masked: {a0} and {a1}. Obeche has {a2:dec0} hypertension cases (safe to publish); Baobab appendicitis "
             "shows '{a3}', so no patient can be singled out."),
    "4.13.6": dict(
        concept=("Purpose and legal basis", "use data only for the purpose people were told, with a lawful basis."),
        about="Three purposes and whether each is OK.",
        link="The same data can be fine for care and wrong for marketing: the purpose decides."),
    "4.13.7": dict(
        concept=("Bias and fairness", "check results by group; a rule can treat groups unequally."),
        about="Loan applicants and approvals in five states.",
        link="Approval rates: Lagos {a0}, Kano {a1}, Borno {a2}, against {a3} overall. A gap this large must be explained "
             "before the rule is trusted."),
    "4.13.8": dict(
        concept=("Retention and secure handling", "keep data only as long as needed, encrypt it, never email raw "
                 "records."),
        link="An encrypted file that is lost or forwarded still cannot be opened."),
    "4.13.9": dict(
        concept=("Governance", "a named owner, an access list and a review date for each dataset."),
        about="One governance register row.",
        link="When something goes wrong, everyone knows who owns the data and who had access."),
}

T414 = {
    "4.14.1": dict(
        concept=("Benchmark fitness", "a benchmark is usable only if it matches your definition, period and "
                 "population."),
        about="Three checks comparing Mercyland with the benchmark.",
        link="Any 'No' means the comparison is unfair until it is adjusted (4.14.3)."),
    "4.14.2": dict(
        concept=("Extract and verify", "copy the benchmark figures, then recompute the source's own total."),
        about="Benchmark ALOS by ward type as copied from the PDF, with the PDF's total row.",
        link="Our average is {a0:dec1} and it matches the PDF ({a1}): the copy is complete and correct."),
    "4.14.3": dict(
        concept=("Reconciling periods", "convert to the same period before comparing."),
        about="Mercyland admissions for Jan-Mar 2025; the benchmark is 220 admissions a year.",
        link="20 a month becomes {a1} a year, {a2} above the benchmark. Comparing a quarter with a year directly "
             "would have shown the opposite."),
    "4.14.4": dict(
        concept=("Missing data and uncertainty", "report how much is missing; small samples are uncertain."),
        about="ALOS for four wards; two have not reported.",
        link="{a0} of wards are missing, so the {a1:dec1} average describes only half the hospital and must be "
             "reported with that caveat."),
    "4.14.5": dict(
        concept=("Decision memo", "finding → comparison → caveat → decision, in four lines."),
        about="The four memo lines.",
        link="Mercyland's ALOS is {a0} above the benchmark: the memo turns that gap into a decision with its caveat "
             "stated."),
}
