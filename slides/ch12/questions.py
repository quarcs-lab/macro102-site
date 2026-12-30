# The questions of the class on Chapter 12. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch12-monetary-policy-and-the-phillips-curve.html"

DECK = {
    "label": "Chapter 12",
    "title": "Monetary policy and the Phillips curve",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch12/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book, and it has its own central bank. "
             "Short-run output is the distance between output and its normal level, potential output, in percent.",
    # the sections of a chapter have no numbers, so the keys are words
    "sections": {
        "mp": ("The MP curve", "the-mp-curve-a-nominal-rate-that-moves-the-real-rate"),
        "ismp": ("The IS/MP diagram", "the-ismp-diagram"),
        "phillips": ("The Phillips curve", "the-phillips-curve"),
        "model": ("The full short-run model", "the-full-short-run-model-is-mp-and-the-phillips-curve-together"),
        "rule": ("An interest-rate rule", "looking-ahead-an-interest-rate-rule-the-taylor-rule"),
        "money": ("Money demand and money supply", "microfoundations-money-demand-money-supply-and-the-policy-rate"),
        "chain": ("The structure of the short-run model", "fig.-1-the-structure-of-the-short-run-model"),
        "fedfunds": ("The federal funds rate", "fig.-2-the-federal-funds-rate"),
        "raise": ("Raising the interest rate", "fig.-4-raising-the-interest-rate-in-the-ismp-diagram"),
        "bust": ("After a housing bubble", "fig.-5-stabilizing-the-economy-after-a-housing-bubble"),
        "yield": ("The yield curve", "fig.-6-the-yield-curve-for-u.s.-treasuries"),
        "curve": ("The figure of the Phillips curve", "fig.-7-the-phillips-curve"),
        "oil": ("An oil price increase", "fig.-8-an-oil-price-increase"),
        "history": ("Inflation in the United States", "fig.-9-inflation-in-the-united-states"),
        "tight": ("Tightening monetary policy", "fig.-10-tightening-monetary-policy"),
        "years": ("The disinflation over time", "fig.-12-the-disinflation-over-time"),
        "slowdown": ("A slowdown taken for a recession", "fig.-13-mistaking-a-slowdown-in-potential-for-a-recession"),
        "covid": ("Inflation in the pandemic", "fig.-15-consumer-price-index-inflation-in-the-united-states"),
        "income": ("Income and consumption", "fig.-17-income-and-consumption"),
        "mistake": ("The Great Inflation", "worked-exercise-the-great-inflation"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 1 and 8.** Bank for International Settlements, central bank policy rates; World Bank, World Development Indicators; OECD, Economic Outlook and financial market statistics.",
        "**Question 2.** U.S. Department of the Treasury, daily par yield curve rates.",
        "**Questions 3, 4, 5, and 7.** The models of Chapter 12 with the numbers of Islandia, an imaginary country.",
        "**Question 6.** Board of Governors of the Federal Reserve System, Treasury bills of three months, and U.S. Bureau of Labor Statistics, consumer prices, both through FRED.",
    ],
}

QUESTIONS = [
    {
        "title": "The same interest rate in two countries",
        "text": "In 2022, the central banks of Brazil and Türkiye had the same interest rate on average: 12.6 percent.",
        "predict": "After inflation, where was it expensive to borrow: in both countries, in one of them, or in neither?",
        "do": "Run the two cells. Subtract inflation from the interest rate, for each country.",
        "look": "Who gains when inflation is far above the interest rate: the person who borrows, or the one who lends?",
        "more": "Write 2025 in the place of 2022, in both cells. Where is it expensive to borrow now?",
        "code": ['pm.facts.policy_interest_rate(["Brazil", "Türkiye"], year=2022).plot()',
                 'pm.facts.inflation(["Brazil", "Türkiye"], year=2022).plot()'],
        "section": "mp",
        "minutes": 4,
        "note": "The graphs do not show the difference, so students must calculate it. Collect the two numbers on the board, with their sign.",
    },
    {
        "title": "Ten years, or three months",
        "text": "From January 2022 to April 2023, the central bank of the United States raised its rate from 0.1 to 4.8 percent. "
                "The rate that the government pays for three months followed.",
        "predict": "By how much did its rate for a loan of ten years rise: about 5 points, about 2, or 0?",
        "do": "Run the cell. Compare the two lines at 3 months, and at 10 years.",
        "look": "What did lenders expect for the interest rates of the years after 2023?",
        "more": 'Add **"2026-10"** to the list of dates. What is different now?',
        "code": 'pm.facts.interest_rates_by_maturity(dates=["2022-01", "2023-04"]).plot()',
        "section": "yield",
        "minutes": 3,
        "note": "These are loans to the government of the United States, on the first trading day of the month. "
                "Hint for a quiet room: a lender can give one loan of ten years, or ten loans of one year.",
    },
    {
        "title": "Inflation rises, and the central bank waits",
        "text": "Islandia is our imaginary country. Its central bank has an interest rate of 7 percent. Inflation is 2 percent, and output is at potential. "
                "Now inflation rises to 4 percent, and the central bank does nothing.",
        "predict": "What happens to output: a slump, a boom, or nothing?",
        "do": "Move the slider **pi** from 2 to 4.",
        "look": "The central bank did not touch its rate. What became cheaper, and for whom?",
        "more": "Move **i** until output is back at potential. By how many points did the rate have to rise?",
        "code": "pm.is_mp().plot()",
        "section": "ismp",
        "minutes": 3,
        "note": "Introduce Islandia: the imaginary island of the book, with its own central bank. The line above the graph suggests another experiment, "
                "with the slider a. It is question 4, so ask students to leave a at zero for now.",
    },
    {
        "title": "Demand falls, and the central bank answers",
        "text": "House prices in Islandia fall, and families spend less. At the old interest rate, output is 4 percent below potential.",
        "predict": "Which cut of the interest rate brings output back: 1, 2, or 4 points?",
        "do": "Move the slider **a** from 0 to −4. Then move **i** down until output is at potential.",
        "look": "Why is the cut not as large as the slump? What must a central bank know to do this in real life?",
        "more": "Firms react less to interest rates: move **b** to 1. How large is the cut now?",
        "code": "pm.is_mp().plot()",
        "section": "bust",
        "minutes": 3,
        "note": "Give the unit: a is a fall of demand in percent of potential output. The mind map of the title slide shows a smaller fall of demand, so its cut is not the answer here. After students move a, the text above the graph names the new rate, "
                "so the predictions must be on paper before.",
    },
    {
        "title": "Oil becomes more expensive, once",
        "text": "Inflation in Islandia is 2 percent. The price of oil jumps, and adds 3 points to inflation in year 1. "
                "Then oil stays at its new price. Output is always at potential.",
        "predict": "What is inflation in year 10: 2 percent, 5 percent, or more than 10 percent?",
        "do": "Move the slider **o** from 0 to 3.",
        "look": "The shock came only once. Who keeps inflation where it is in the years after?",
        "more": "Which **Y_tilde**, for five years, brings inflation back to 2 percent?",
        "code": 'pm.phillips_curve().plot("path")',
        "section": "oil",
        "minutes": 3,
        "note": "The line above the graph also speaks about inflation of 10 percent and pi_start. That is another experiment. Ask students to move only o. "
                "Hint: which inflation do firms expect when they set the prices of year 2?",
    },
    {
        "title": "Was money expensive in 1980?",
        "text": "The government of the United States paid 7.2 percent for a loan of three months in 1978, and 11.4 percent in 1980.",
        "predict": "After inflation, was this loan in 1980 more expensive than in 1978, cheaper, or the same?",
        "do": "Run the cell. Compare the two lines in 1978, in 1980, and in 1982.",
        "look": "In which year does the real rate jump? What did the central bank do differently in that year?",
        "more": "Write 2015 and 2025 in the place of the two years. How expensive was this loan in 2022?",
        "code": 'pm.facts.nominal_and_real_interest_rates("United States", start=1975, end=1985).plot()',
        "section": "history",
        "minutes": 3,
        "note": "This is the rate of a safe loan of three months, which stays close to the rate of the central bank. "
                "The next table has the rate of the central bank itself, so the numbers differ a little.",
    },
    {
        "title": "How to pay less for lower inflation",
        "text": "Islandia lowers inflation from 10 to 4 percent. Plan A: output is 4 percent below potential for three years. "
                "The loss is 12 percent of the output of one year.",
        "predict": "What makes this cheaper: a slow plan of six years, or firms that react twice as fast?",
        "do": "Slow plan: **Y_tilde** −2, **years** 6. Fast firms: **Y_tilde** −2, **years** 3, **nu** 1. Read the loss above the graph.",
        "look": "Why does one of the two not help? What could make firms react faster?",
        "more": "Fast firms, and only one year: which **Y_tilde**?",
        "code": 'pm.phillips_curve(pi_start=10, Y_tilde=-4, years=3).plot("path")',
        "section": "years",
        "minutes": 4,
        "note": "Explain the unit first: 4 percent of the output of one year, three times, is 12 percent. The book calls it 12 percent-years. "
                "Check that inflation ends at 4 percent in all plans, because only then the losses can be compared.",
    },
    {
        "title": "Two minutes about one central bank",
        "text": "Tell the story of one central bank since 2015, with one graph and one number.",
        "predict": "Take one country, and write what you expect: when prices rose fast in 2021 and 2022, was the real interest rate above or below zero?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Chile"\npm.facts.inflation(country, start=2015).plot()',
                 "pm.facts.policy_interest_rate(country, start=2015).plot()",
                 "pm.facts.nominal_and_real_interest_rates(country, start=2015).plot()"],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The data have about 50 countries with an interest rate. Members of the euro area, such as Germany, have no rate of their own: "
                "write \"Euro area\" in the second cell. Ecuador, Nigeria, and Vietnam have no interest rate in these data.",
    },
]
