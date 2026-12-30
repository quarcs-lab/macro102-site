# The questions of the class on Appendix C. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/appC-math-review-for-macroeconomics.html"

DECK = {
    "label": "Appendix C",
    "title": "Math review for macroeconomics",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/appC/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "The code is ready. In some cells you change one number, and in one cell you change one line. "
             "Islandia is the imaginary country of the book.",
    "sections": {
        "C.1": ("Notation, functions and equations", "c.1-notation-functions-and-equations"),
        "C.2": ("Percentages, ratios and index numbers", "c.2-percentages-ratios-and-index-numbers"),
        "C.3": ("Exponents and exponential growth", "c.3-exponents-and-exponential-growth"),
        "C.3.1": ("The Rule of 70", "c.3.1-the-rule-of-70"),
        "C.4": ("Logarithms", "c.4-logarithms"),
        "C.4.1": ("The ratio scale", "c.4.1-the-ratio-scale"),
        "C.5.1": ("The growth rules", "c.5.1-the-growth-rules"),
        "C.6.2": ("The Fisher equation when inflation is high", "c.6.2-the-fisher-equation-when-inflation-is-high"),
        "C.7": ("Derivatives and marginal thinking", "c.7-derivatives-and-marginal-thinking"),
        "C.7.1": ("Elasticities and returns to scale", "c.7.1-elasticities-and-returns-to-scale"),
        "C.7.2": ("Numerical derivatives", "c.7.2-numerical-derivatives"),
        "C.8": ("Optimization", "c.8-optimization"),
        "C.9.2": ("A nonlinear equation: the Solow steady state", "c.9.2-a-nonlinear-equation-the-solow-steady-state"),
        "C.10": ("Difference equations", "c.10-difference-equations-how-macro-variables-move-over-time"),
        "C.10.1": ("Stability and speed", "c.10.1-interactive-stability-and-speed"),
        "C.10.5": ("The public debt ratio", "c.10.5-example-4-the-public-debt-ratio"),
        "C.12": ("Present value and discounting", "c.12-present-value-and-discounting"),
        "C.12.3": ("Bonds, stocks and investment projects", "c.12.3-bonds-stocks-and-investment-projects"),
        "C.13": ("Describing macro data", "c.13-describing-macro-data-averages-volatility-trends-and-cycles"),
        "C.13.2": ("Correlation: the Phillips curve in the data", "c.13.2-correlation-the-phillips-curve-in-the-data"),
        "C.15": ("Concluding remarks", "c.15-concluding-remarks"),
    },
    "sources": [
        "**Question 1.** OECD Data Explorer, harmonised unemployment rates, through FRED.",
        "**Questions 2 and 8.** Maddison Project Database 2023 (Bolt and van Zanden 2024): GDP per person in dollars of 2022.",
        "**Question 3.** Short-term interest rates: OECD, and for the United States the Federal Reserve through FRED. "
        "Inflation: the table of Section C.6.2 of the book.",
        "**Questions 4, 5, 6, and 7.** Numbers of imaginary countries and bonds.",
    ],
}

QUESTIONS = [
    {
        "title": "Where did unemployment rise more?",
        "text": "In January 2007, the unemployment rate was 8.3 percent in Spain and 2.9 percent in Iceland. "
                "By December 2010, it was much higher in both countries.",
        "predict": "Where was the rise larger: in Spain, in Iceland, or does it depend on how you measure it?",
        "do": "Run the cell: it gives the rise in points. Then change the last line to `100 * (after - before) / before`.",
        "look": "A newspaper wants to name the country with the larger rise. What do you answer?",
        "more": "Write **\"Greece\"** in the place of Iceland. Is it the same story?",
        "code": 'rates = pm.facts.unemployment_rate(["Spain", "Iceland"], start=2007, end=2010).data\n'
                'before, after = rates.iloc[0], rates.iloc[-1]\n'
                'after - before',
        "section": "C.2",
        "minutes": 3.5,
        "note": "The word before is the first month, January 2007, and after is the last month, December 2010. "
                "Students change only the last line. Help them with the brackets. "
                "Under the two numbers, the cell prints the word dtype. It says how the computer stores them, and nobody needs it.",
    },
    {
        "title": "Two periods of growth in Botswana",
        "text": "From 1960 to 2022, income per person in Botswana rose from 728 to 21,097 dollars. Compare two periods: from 1970 to 1980, and from 2000 to 2010.",
        "predict": "In which period was growth faster, in percent a year: the first, the second, or about the same?",
        "do": "Run the first cell. In which period does the line rise more? Then run the second cell: a ratio scale.",
        "look": "The two graphs have the same data. Which one answers the question, and why?",
        "more": "Write **\"South Korea\"** in both cells. Is it the same story?",
        "code": ['pm.facts.income_per_person("Botswana", start=1960).plot()',
                 'pm.facts.income_per_person("Botswana", start=1960, form="log").plot()'],
        "section": "C.4.1",
        "minutes": 4,
        "note": "Let students hold a pen on the screen, from the first year of a period to the last one, and compare the slopes. "
                "The line has a jump in 1989. It is in neither of the two periods. "
                "Quick students can put form=\"growth\", by=\"decade\" into the cell, and see the numbers.",
    },
    {
        "title": "A saver in Argentina",
        "text": "In 2024, the interest rate in Argentina was 55.7 percent, and prices rose by 219.9 percent. "
                "The quick rule gives a saver a real interest rate of −164.2 percent.",
        "predict": "How much of its value did the money lose: about half, almost all, or more than all?",
        "do": "Run the cell. Then write the numbers of the United States: **i, pi = 5.0, 3.0**.",
        "look": "Which of the two numbers do you trust in each country, and why?",
        "more": "Write 95.8 and 133.5: Argentina in 2023. How large is the error?",
        "code": 'i, pi = 55.7, 219.9          # the interest rate, and inflation\n\n'
                'quick = i - pi\n'
                'exact = 100 * ((1 + i / 100) / (1 + pi / 100) - 1)\n'
                'print(f"quick rule: {quick:.1f} percent    exact: {exact:.1f} percent")',
        "section": "C.6.2",
        "minutes": 3.5,
        "note": "In the cell, i is the interest rate and pi is inflation, both in percent. It is not the number 3.14. "
                "Hint for a quiet room: the saver lends 100 pesos and gets 155.7 pesos back. What cost 100 pesos before costs 319.9 pesos now.",
    },
    {
        "title": "One more machine in two countries",
        "text": "Output per person is the cube root of capital per person. Country A has a capital of 1. Country B has 64, "
                "and 4 times the output. Both get one small new machine.",
        "predict": "How many times as much does it bring in A as in B: 4, 16, or 64?",
        "do": "Run the cell: the slope in A. Then write **k = 64** for B. Divide the first number by the second.",
        "look": "Why does the same machine bring so little in B?",
        "more": "With k = 1, write h = 10. Why is the result smaller?",
        "code": 'def output(k):\n    return k ** (1 / 3)\n\n'
                'k = 1\n'
                'h = 0.001          # the size of the new machine\n'
                '(output(k + h) - output(k)) / h',
        "section": "C.7.2",
        "minutes": 3.5,
        "note": "The number h is very small, so the result is the slope of the curve at k: the extra output for each unit of new capital. "
                "Check on the board that the cube root of 64 is 4, because 4 times 4 times 4 is 64.",
    },
    {
        "title": "Half of the way back",
        "text": "After a crisis, unemployment in Islandia is 10 points above its normal rate. "
                "Each month, 90 percent of the gap of the month before is still there.",
        "predict": "After how many months is the gap below 5 points: 5, 7, or 12?",
        "do": "Run the cell. Then write **a = 0.8**, and run it again.",
        "look": "By how much does the gap fall in the first month, and in the last one? Why?",
        "more": "Write a = 1.1, and then a = -0.5. What happens to the gap?",
        "code": 'a = 0.9          # the part of the gap that is still there one month later\ngap = 10\n'
                'for month in range(1, 13):\n'
                '    gap = a * gap\n'
                '    print(month, round(gap, 2))',
        "section": "C.10.1",
        "minutes": 3,
        "note": "Each line shows the month and the gap in points. The loop repeats one step: the new gap is a times the old gap. "
                "Islandia is the imaginary country of the book.",
    },
    {
        "title": "A budget without a deficit",
        "text": "The government of Islandia owes 99.5 percent of GDP. It pays 3 percent of interest, and GDP grows by 4 percent. "
                "Now taxes pay for everything except the interest: the primary deficit is zero.",
        "predict": "In 60 years, is the debt ratio still 99.5 percent, higher, or lower?",
        "do": "Move the slider **d** from 2 to 0. Then move **i** from 0.03 to 0.05.",
        "look": "The budget is the same in both cases. What decides where the ratio goes?",
        "more": "Leave **i** at 0.05. Which **d** keeps the ratio near 99.5?",
        "code": 'pm.government_debt(d=2).plot()',
        "section": "C.10.5",
        "minutes": 4,
        "note": "The cell starts with a primary deficit of 2 percent of GDP, so students must move the slider d first. "
                "Collect predictions before anybody runs the cell. The rates are fractions on the page: 0.03 is 3 percent.",
    },
    {
        "title": "The short bond and the long bond",
        "text": "A bond pays 100 dollars once, at the end. The interest rate rises from 2 to 6 percent. "
                "A bond that pays in 10 years then loses 32 percent of its value.",
        "predict": "How much does a bond lose that pays in 30 years: about 30, 50, or 70 percent?",
        "do": "Run the cell. Then write **years = 30**, and run it again. What part of the price is lost?",
        "look": "Both bonds pay 100 dollars. What do the 20 more years change, and why?",
        "more": "Write years = 100. What is left of the price?",
        "code": 'years = 10          # the years until the bond pays\n'
                'for rate in [0.02, 0.06]:\n'
                '    price = 100 / (1 + rate) ** years\n'
                '    print(rate, round(price, 1))',
        "section": "C.12.3",
        "minutes": 3.5,
        "note": "The first number of each line is the interest rate, and the second one is the price today. "
                "The loss in percent is one minus the second price divided by the first one.",
    },
    {
        "title": "Two minutes about one country",
        "text": "Choose a country. Use two tools of this class to describe its growth since 1960.",
        "predict": "Take one country, and write what you expect: is its income twice, five times, or ten times the income of 1960?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph and one number. Say which tool gives the number, and one thing that the number hides.",
        "open": True,
        "code": ['country = "Peru"\n'
                 'income = pm.facts.income_per_person(country, start=1960).data[country]\n'
                 'years = income.index[-1] - income.index[0]\n'
                 'times = income.iloc[-1] / income.iloc[0]\n'
                 'growth = 100 * (times ** (1 / years) - 1)\n'
                 'print(f"{times:.1f} times in {years} years, or {growth:.2f} percent a year")',
                 'pm.facts.income_per_person(country, start=1960, form="log").plot()',
                 'pm.facts.income_per_person(country, start=1960, form="growth", by="decade").plot()'],
        "section": "C.13",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The cells work for more than 160 countries. The data of some of them begin after 1960, and the first cell then counts the years by itself. "
                "The Rule of 70 is a good second tool: 70 divided by the growth rate.",
    },
]
