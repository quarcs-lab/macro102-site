# The questions of the class on Chapter 11. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch11-the-is-curve.html"

DECK = {
    "label": "Chapter 11",
    "title": "The IS curve",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch11/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book, and Mainland is its neighbor. "
             "Short-run output says how far output is above or below potential output, in percent. At potential, it is zero.",
    "sections": {
        "11.1.1": ("The IS curve", "the-is-curve-1"),
        "11.1.2": ("The multiplier", "the-multiplier"),
        "11.1.3": ("Permanent income and consumption smoothing", "permanent-income-and-consumption-smoothing"),
        "fig1": ("Introducing the IS curve", "fig.-1-introducing-the-is-curve"),
        "fig2": ("The IS curve and its slope", "fig.-2-the-is-curve"),
        "fig3": ("An increase in the real interest rate", "fig.-3-an-increase-in-the-real-interest-rate-to-r"),
        "fig4": ("An aggregate demand shock", "fig.-4-an-aggregate-demand-shock"),
        "guide": ("What the model predicts", "what-the-model-predicts"),
        "rounds": ("Key numbers: the multiplier", "key-numbers-the-multiplier"),
        "fig5": ("The life-cycle model of consumption", "fig.-5-the-life-cycle-model-of-consumption"),
        "fig6": ("The unemployment forecasts of 2009", "fig.-6-unemployment-forecasts-from-the-congressional-budget-office"),
        "misses": ("Key numbers: forecasts against outcomes", "key-numbers-forecasts-against-outcomes"),
        "fig7": ("A reduction in the real interest rate", "fig.-7-a-reduction-in-the-real-interest-rate"),
        "fig8": ("Pessimistic consumers", "fig.-8-pessimistic-consumers"),
        "fig9": ("Improvements in information technology", "fig.-9-improvements-in-information-technology"),
        "end": ("Concluding remarks", "concluding-remarks"),
        "problems": ("Practice problems", "practice-problems"),
    },
    "sources": [
        "**Questions 2, 3, 4, and 5.** The model of Chapter 11 with the numbers of Islandia, an imaginary country.",
        "**Questions 1 and 6.** U.S. Bureau of Economic Analysis, through FRED: private investment by type, and real income and consumption of households.",
        "**Question 7.** U.S. Bureau of Labor Statistics, through FRED; Congressional Budget Office, letter of February 11, 2009.",
        "**Question 8.** OECD, Economic Outlook and financial market statistics; World Bank, World Development Indicators and Global Database of Inflation; for the United States also the Bureau of Economic Analysis and the Congressional Budget Office.",
    ],
}

QUESTIONS = [
    {
        "title": "Houses and machines when money becomes expensive",
        "text": "From late 2021 to late 2023, the real interest rate of the United States rose by 3.4 points. "
                "Investment has two large parts: new houses, and buildings and machines of firms.",
        "predict": "Which part fell from 2021 to 2023, in percent of GDP: houses, buildings and machines, or both?",
        "do": "Run the cell. Compare 2021 with 2023.",
        "look": "Who pays for a house, and who pays for a machine? Why could one of them react more to the interest rate?",
        "more": "Write 2005 in the place of 2015. Which part fell first?",
        "code": 'pm.facts.investment_by_type("United States", start=2015).plot()',
        "section": "fig1",
        "minutes": 4,
        "note": "The numbers are averages of a whole year, so 2021 is mostly before the rise, and 2023 is near its end. "
                "The third small line shows goods that firms made and did not sell yet. Leave it out.",
    },
    {
        "title": "Firms that react more strongly",
        "text": "Islandia is our imaginary country. New capital earns 5 percent, and the interest rate is 7 percent. So output is 4 percent below potential. "
                "Now firms react more strongly to the interest rate: b rises from 2 to 3.",
        "predict": "Does the line become steeper or flatter? Is output now 3, 5, or 6 percent below potential?",
        "do": "Move the slider **b** from 2 to 3.",
        "look": "One point of the line does not move. Which one is it, and why?",
        "more": "Move **b** to 0.5. What can a central bank do in such a country?",
        "code": "pm.is_curve(R=7).plot()",
        "section": "fig2",
        "minutes": 3,
        "note": "Many students read \"more strongly\" as \"steeper\". Ask them to sketch both lines first. "
                "The interest rate is on the vertical axis, and output is on the horizontal one.",
    },
    {
        "title": "Fewer orders from Mainland",
        "text": "Mainland has a recession and buys fewer boats. The exports of Islandia fall by 4 percent of potential output: "
                "a goes from 0 to -4. The central bank wants output back at potential.",
        "predict": "Which interest rate does it need: 1, 3, or 4 percent?",
        "do": "Move the slider **a** to -4. Then move **R** until output is zero again.",
        "look": "Which of your two moves changed the line? Who buys the output now?",
        "more": "Move **b** to 1. Which interest rate does the bank need now?",
        "code": "pm.is_curve().plot()",
        "section": "guide",
        "minutes": 4,
        "note": "Ask first where output lands after the fall of exports, before the central bank does anything. "
                "Then ask how much one point of the interest rate adds.",
    },
    {
        "title": "A higher interest rate, and better machines",
        "text": "The interest rate in Islandia rises from 5 to 7 percent. At the same time, new technology makes machines better: "
                "the return on new capital, r_bar, rises from 5 to 8 percent.",
        "predict": "Is output now below potential, at potential, or above it? By how much?",
        "do": "The cell starts at R = 7. Move the slider **r_bar** from 5 to 8.",
        "look": "The news says only that the interest rate went up. What else must you know?",
        "more": "Move **b** to 3. Does output move toward potential, or away from it?",
        "code": "pm.is_curve(R=7).plot()",
        "section": "fig9",
        "minutes": 3,
        "note": "Hint for a quiet room: a firm borrows 100 at the new interest rate, and it buys a machine with the new return. Does the project pay?",
    },
    {
        "title": "The first loss is not the last one",
        "text": "Spending in Islandia falls by 3 percent of potential output. Households who lose income buy less, too: "
                "for each unit of lost income, they cut one half, so x is 0.5.",
        "predict": "How far does output fall in the end: 3, 4.5, or 6 percent, or without end?",
        "do": "Move the slider **a** from 0 to -3.",
        "look": "How does each round follow from the round before? What decides whether the sum stops?",
        "more": "Move **x** to 0.2. What could make x small in a real country?",
        "code": 'pm.is_curve(x=0.5).plot("multiplier")',
        "section": "11.1.2",
        "minutes": 4,
        "note": "Let students write the first three rounds on paper before they move the slider.",
    },
    {
        "title": "Money from the government in March 2021",
        "text": "In March 2021, the United States sent payments to households. Their real income after taxes "
                "was 23 percent higher than in February.",
        "predict": "How much higher was their consumption: not at all, about 4 percent, or about 23 percent?",
        "do": "Run the cell. Compare February with March 2021 on both lines.",
        "look": "What did households do with the rest of the money? Does this fit a household that plans for its whole life?",
        "more": "In April 2020 income rose, and consumption fell. Why?",
        "code": 'pm.facts.household_income_and_consumption("United States", start=2019, end=2022).plot()',
        "section": "11.1.3",
        "minutes": 4,
        "note": "Each month counts at a yearly rate. Students who know the slide on the gift of 50,000 dollars will predict almost no change: "
                "ask them for the reason, and ask the others for theirs.",
    },
    {
        "title": "The forecasts of 2009",
        "text": "In February 2009, the United States passed a program of 797 billion dollars against the recession. "
                "Experts forecast unemployment with the program and without it.",
        "predict": "At the end of 2009, unemployment was higher than even the forecast without the program. For how many years did it stay higher: 1, 3, or 7?",
        "do": "Run the cell. Compare what happened with the forecast without the program.",
        "look": "Did the program do harm? Find two different reasons for a miss like this.",
        "more": "When do the three forecasts meet, and why?",
        "code": "pm.facts.unemployment_forecasts(end=2017).plot()",
        "section": "fig6",
        "minutes": 3,
        "note": "The forecasts are for the fourth quarter of each year, so students compare the end of the year. The mind map of the title slide shows the miss of 2009, but not how long it lasted. "
                "The sentence above the graph says that nobody can see the economy without the program. Use it: the forecast itself can be wrong.",
    },
    {
        "title": "Two minutes about one country",
        "text": "Tell the story of one country: its real interest rate and its short-run output, with one graph and one number.",
        "predict": "Take one country, and write what you expect: was output low in the years with a high real interest rate?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. In the last one, each point is a year, and the points do not follow one IS curve. "
                "Write the fact, the number, and one shock that moved the curve.",
        "open": True,
        "code": ['country = "Japan"\npm.facts.nominal_and_real_interest_rates(country, start=1995).plot()',
                 "pm.facts.short_run_output(country, start=1995).plot()",
                 'pm.is_curve().plot("data", country=country)'],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The last graph is the lesson: demand shocks move the curve, and the central bank raises the interest rate when output is high. "
                "So the points can slope up, although each IS curve slopes down. "
                "Good choices are Japan, Germany, Mexico, South Korea, the United Kingdom, Türkiye, and Bolivia. "
                "Peru, Brazil, India, and Indonesia have the first and the last graph, but not the second one. "
                "The first graph uses short loans minus inflation. For the United States this rate rose by 5.6 points from 2021 to 2023, "
                "more than the 3.4 points of the first slide, which come from bonds of ten years.",
    },
]
