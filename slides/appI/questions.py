# The questions of the class on Appendix I. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/appI-the-dsge-model-of-smets-and-wouters.html"

DECK = {
    "label": "Appendix I",
    "title": "The DSGE model of Smets and Wouters",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/appI/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "In some cells you change one number or one name. The model of Smets and Wouters describes the United States. "
             "Islandia is the imaginary country of the book.",
    "sections": {
        "I.1": ("From Chapter 15 to an estimated model", "i.1-from-chapter-15-to-an-estimated-model"),
        "I.2": ("Setup", "i.2-setup"),
        "I.3": ("The model, equation by equation", "i.3-the-model-equation-by-equation"),
        "I.4": ("Reading the model file with care", "i.4-reading-the-model-file-with-care"),
        "I.5": ("Solving the model", "i.5-solving-the-model-and-the-impulse-response-function"),
        "I.6": ("A monetary policy shock", "i.6-a-monetary-policy-shock"),
        "I.7": ("A TFP shock", "i.7-a-tfp-shock"),
        "I.8": ("A rise in government purchases", "i.8-a-rise-in-government-purchases"),
        "I.9": ("A financial friction shock", "i.9-a-financial-friction-shock"),
        "I.10": ("The shocks that Chapter 15 does not show", "i.10-the-shocks-that-chapter-15-does-not-show"),
        "I.11": ("Which frictions matter? Experiments", "i.11-which-frictions-matter-experiments"),
        "I.12": ("The numbers of the file, and the corrected equation", "i.12-the-files-own-numbers-and-the-corrected-equation"),
        "I.13": ("Go further", "i.13-go-further"),
        "I.14": ("Concluding remarks", "i.14-concluding-remarks"),
    },
    "sources": [
        "**Question 1.** The labor market of Chapter 15 with a sticky wage, for Islandia, an imaginary country.",
        "**Question 2.** Board of Governors of the Federal Reserve System, through FRED: the federal funds rate, average of each month.",
        "**Question 3.** The Phillips curve of Appendix I in a short form. Its two weights come from the estimates of Smets and Wouters (2007).",
        "**Questions 4 and 5.** Responses of GDP in the model of Smets and Wouters (2007), computed in Appendix I and rounded to two decimals.",
        "**Questions 6 and 7.** The consumption equation of Appendix I alone, without hours of work, with rounded estimates.",
        "**Question 8.** Central banks, OECD, and other sources: each graph names its own under the picture.",
    ],
}

QUESTIONS = [
    {
        "title": "How long does a wage last?",
        "text": "In Islandia, a high interest rate lowers prices by 5 percent. Wages are sticky: half of them stay the same in each quarter. "
                "So a wage lasts 2 quarters on average.",
        "predict": "In the United States, 74 percent stay the same. How long does a wage last: 2.5, 4, or 8 quarters?",
        "do": "Move the slider **xi** from 0.50 to 0.74. Compare employment in quarter 4.",
        "look": "The loss in quarter 0 is the same. Why does it last longer?",
        "more": "Move **xi** to 0.90. What changes?",
        "code": 'pm.dsge(W_bar=2/3, xi=0.50).change(P=0.95).plot("impulse response")',
        "section": "I.3",
        "minutes": 3.5,
        "note": "Chapter 15 kept the wage fixed. Here it catches up, because some wages change in every quarter. "
                "The slider xi is the share that stays. This is the simple model of Chapter 15, and not yet the one of Smets and Wouters.",
    },
    {
        "title": "From 1 percent to more than 5",
        "text": "In June 2004, the interest rate of the central bank of the United States was 1 percent. The bank then raised it to 5.25.",
        "predict": "How long did this take: one month, half a year, or two years?",
        "do": "Run the cell. Point at the last month with 1 percent, and at the first with 5.2.",
        "look": "The bank could have done it in one day. What do small steps tell people about the next months?",
        "more": "Write **1979** and **1983** as the two years. Were the steps small then?",
        "code": 'pm.facts.policy_interest_rate("United States", start=2003, end=2007).plot()',
        "section": "I.3",
        "minutes": 3,
        "note": "The graph shows the federal funds rate, the rate that the rule of the model describes. "
                "Collect one answer to the last question, and keep it on the board: the class needs it again in question 7.",
    },
    {
        "title": "Two programs, two answers",
        "text": "Costs rise by 1 percent, and 90 percent of this is left in the next quarter. "
                "Inflation is 0.997 times the inflation of the next quarter, plus 0.025 times the costs.",
        "predict": "Program A says that inflation rises by 0.243 points today, and B says 0.025. Which one do you believe?",
        "do": "Run the cell: it puts the answer of B into the equation. Then write **0.243** in the first line.",
        "look": "The residual is the gap between the two numbers. Why are A and B so far apart?",
        "more": "Write 0.5 for **left_over**, and find the right answer.",
        "code": 'answer = 0.025        # inflation today, in points\n'
                'left_over = 0.9       # the share that is left in the next quarter\n'
                'next_quarter = left_over * answer\n'
                'equation = 0.997 * next_quarter + 0.025 * 1\n'
                'print("inflation today:      ", answer)\n'
                'print("the equation asks for:", round(equation, 3))\n'
                'print("residual:             ", abs(round(answer - equation, 3)))',
        "section": "I.5",
        "minutes": 4,
        "note": "The equation is the Phillips curve of Act I without past inflation. The weight 0.025 is its slope with the estimates of Smets and Wouters. "
                "Inflation fades like the costs, so tomorrow it is 90 percent of today. A residual is what is left when we take one side of an equation from the other.",
    },
    {
        "title": "Four surprises in a row",
        "text": "One surprise of 1 point lowers GDP most in quarters 3 and 4, by 0.35 percent. The model is linear, so effects add up. "
                "Now the central bank surprises people in each of the first four quarters.",
        "predict": "What is the largest fall of GDP: about 0.35, 0.7, or 1.4 percent? In which quarter?",
        "do": "Run the cell. Then write **[1, 1, 1, 1]** in the first line.",
        "look": "The last surprise comes in quarter 4. Why is GDP lowest later than that?",
        "more": "Try **[1, -1, 0, 0]**: the bank takes its surprise back.",
        "code": 'surprises = [1, 0, 0, 0]     # points, in quarters 1, 2, 3, and 4\n'
                'import plotly.express as px\n'
                'one = [-0.20, -0.30, -0.35, -0.35, -0.34, -0.31, -0.27, -0.23, -0.20, -0.17, -0.14, -0.11]\n'
                'gdp = [sum(surprises[s] * one[q - s] for s in range(4) if q >= s) for q in range(12)]\n'
                'px.line(x=range(1, 13), y=gdp, markers=True, range_y=[-1.5, 0.1],\n'
                '        labels={"x": "quarter", "y": "GDP, percent from its trend"})',
        "section": "I.6",
        "minutes": 3.5,
        "note": "The list in the cell is the response of GDP on the slide before, with two decimals. "
                "Point at the graph on the screen: the second surprise is the same curve, one quarter later. Hold the pointer over a dot to read it.",
    },
    {
        "title": "One dollar of public spending",
        "text": "The government buys more: 1 percent of GDP in quarter 1, and a little less in each later quarter. "
                "GDP rises by 0.94 percent at once, so the multiplier is 0.94.",
        "predict": "Add up five years of GDP and five years of purchases. Is the multiplier then about 0.5, 0.9, or 2?",
        "do": "Run the cell. Then write **20** in the first line.",
        "look": "Purchases fade slowly, and the gain of GDP fades fast. Which other part of GDP could fall, and why?",
        "more": "Write 4, and then 8. When is the multiplier below 0.7?",
        "code": 'quarters = 1\n'
                'gdp = [0.94, 0.82, 0.71, 0.63, 0.56, 0.50, 0.45, 0.41, 0.38, 0.35,\n'
                '       0.33, 0.31, 0.29, 0.27, 0.26, 0.25, 0.24, 0.23, 0.22, 0.21]\n'
                'purchases = [0.976**q for q in range(20)]\n'
                'print("multiplier:", round(sum(gdp[:quarters]) / sum(purchases[:quarters]), 2))',
        "section": "I.8",
        "minutes": 3.5,
        "note": "The multiplier says how much GDP rises for each dollar of purchases. Over several quarters, we divide the sum of the gains by the sum of the purchases. "
                "Purchases keep 97.6 percent of their size from one quarter to the next. Ask for a show of hands before the room runs the cell with 20.",
    },
    {
        "title": "People with habits",
        "text": "The central bank surprises with 1 point, and the rate fades slowly. "
                "Without habits, consumption falls most at once, by almost 1 percent.",
        "predict": "Now habits are strong: people compare with the last quarter. Is the largest fall smaller or larger? Does it come at once, after a year, or after three years?",
        "do": "Run the cell. Then write **0.71** for **habit**.",
        "look": "The interest rate is highest in quarter 1. Why does consumption still fall after that?",
        "more": "Write 0.4, and then 0.9. What happens to the quarter of the largest fall?",
        "code": 'habit = 0            # weight of the consumption of the last quarter\n'
                'smoothing = 0.82     # share of the rate that is left in the next quarter\n'
                'import plotly.express as px\n'
                'c, path = 0, []\n'
                'for quarter in range(20):\n'
                '    rates_to_come = 0.25 * smoothing**quarter / (1 - smoothing)\n'
                '    c = habit * c - (1 - habit) / 1.4 * rates_to_come\n'
                '    path.append(round(c, 3))\n'
                'px.line(x=range(1, 21), y=path, markers=True, range_y=[-1.1, 0.1],\n'
                '        labels={"x": "quarter", "y": "consumption, percent from its trend"})',
        "section": "I.11",
        "minutes": 4,
        "note": "The cell has only the consumption equation (I.2), without hours of work, and the real rate falls by the same share in each quarter. "
                "Students change the first line only. A surprise of 1 point a year is 0.25 a quarter. The sum in the loop is the rate of today and of all later quarters.",
    },
    {
        "title": "A surprise that is over at once",
        "text": "The cell is the one of question 6 with strong habits. Consumption falls by 0.52 percent at most. "
                "Now the central bank does not smooth: its rate is back to normal after one quarter.",
        "predict": "The first quarter has the same rate as before. Is the largest fall now half of 0.52, a quarter, or a tenth?",
        "do": "Run the cell. Then write **0** for **smoothing**.",
        "look": "What do people look at when they decide how much to spend today?",
        "more": "Write 0.90, a bank that smooths more. How large is the fall?",
        "code": 'smoothing = 0.82     # share of the rate that is left in the next quarter\n'
                'habit = 0.71         # weight of the consumption of the last quarter\n'
                'c, path = 0, []\n'
                'for quarter in range(20):\n'
                '    rates_to_come = 0.25 * smoothing**quarter / (1 - smoothing)\n'
                '    c = habit * c - (1 - habit) / 1.4 * rates_to_come\n'
                '    path.append(c)\n'
                'print("largest fall:", round(min(path), 2), "percent, in quarter", path.index(min(path)) + 1)',
        "section": "I.11",
        "minutes": 3.5,
        "note": "The equation is the one of question 6. Remind the room of question 2: the central bank of the United States moved in small steps for two years. "
                "Many students say half, because the first quarter is the same.",
    },
    {
        "title": "Two minutes about one central bank",
        "text": "Does the central bank of your country move in small steps, and what does output do after a high rate? Use one graph and one number.",
        "predict": "Take one country and one period since 1990. Write what you expect: small steps or large ones, and how long until output is lowest?",
        "do": "Write its name in the first line, and run the three cells.",
        "look": "Keep one graph. Write the fact, the number, and one reason why output could have moved without the central bank.",
        "open": True,
        "code": ['country = "Chile"\npm.facts.policy_interest_rate(country, start=1990).plot()',
                 'pm.facts.short_run_output(country, start=1990).plot()',
                 'pm.facts.inflation(country, start=1990).plot()'],
        "section": "I.14",
        "minutes": 3.5,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The second graph has about 40 countries, for example Mexico, Japan, South Korea, Bolivia, the United Kingdom, and Canada. "
                "Members of the euro have no rate of their own today. For a country without short-run output, the third graph is enough: "
                "what did inflation do after the high rate?",
    },
]
