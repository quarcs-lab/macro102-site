# The questions of the class on Chapter 8. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch08-inflation.html"

DECK = {
    "label": "Chapter 8",
    "title": "Inflation",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch08/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book. Its money is the dollar, "
             "and its central bank, the Bank of Islandia, decides how many dollars there are.",
    # the sections of a chapter have no numbers, so the keys are words
    "sections": {
        "overview": ("Model overview", "model-overview"),
        "measure": ("Measuring inflation", "measuring-inflation"),
        "us": ("Inflation in the United States", "fig.-1-the-inflation-rate-in-the-united-states"),
        "old": ("Old prices in new dollars", "table-8.1-and-the-case-study-how-much-is-that"),
        "world": ("Countries with high inflation", "fig.-2-the-percentage-of-countries-experiencing-high-inflation"),
        "quantity": ("The quantity theory of money", "the-quantity-theory-of-money"),
        "solve": ("Solving the quantity theory", "solving-the-model"),
        "neutral": ("What the quantity theory predicts", "what-the-model-predicts"),
        "supply": ("Measures of the money supply", "table-8.2-measures-of-the-money-supply"),
        "velocity": ("Is velocity constant?", "key-numbers-is-velocity-constant"),
        "decades": ("Money and inflation in the United States", "fig.-3-money-growth-and-inflation-in-the-united-states"),
        "countries": ("Money and inflation around the world", "fig.-4-money-growth-and-inflation-around-the-world"),
        "fisher": ("The Fisher equation", "real-and-nominal-interest-rates-the-fisher-equation"),
        "rates": ("Interest rates in the United States", "fig.-5-real-and-nominal-interest-rates-in-the-united-states"),
        "gains": ("Who gains and who loses from inflation", "who-gains-and-who-loses-from-inflation"),
        "press": ("Seigniorage and the causes of high inflation", "seigniorage-and-the-fiscal-causes-of-high-inflation"),
        "hyper": ("Hyperinflations", "fig.-6-hyperinflations-in-argentina-brazil-and-russia"),
        "venezuela": ("Mexico, Nigeria, and Venezuela", "fig.-7-high-inflation-in-mexico-nigeria-and-venezuela"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 3, 5, and 7.** The models of Chapter 8 with the numbers of Islandia, an imaginary country.",
        "**Questions 1, 2, 4, and 8.** World Bank, World Development Indicators; for the United States, U.S. Bureau of Labor "
        "Statistics, through FRED; for budgets and the growth of real GDP, International Monetary Fund, World Economic Outlook.",
        "**Question 6.** Board of Governors of the Federal Reserve System and U.S. Bureau of Labor Statistics, through FRED.",
    ],
}

QUESTIONS = [
    {
        "title": "Three countries and one oil price",
        "text": "In 1974 and again in 1979, oil became much more expensive for the whole world.",
        "predict": "Which country had the highest inflation in 1974: Germany, Japan, or the United States? "
                   "Was its rate about 7, 11, or 23 percent?",
        "do": "Run the cell. Point at the year 1974, and then at 1980.",
        "look": "The price of oil was the same for all three. What else could make their inflation different?",
        "more": "Write **\"Italy\"** in the place of **\"Germany\"**. Does Italy look more like Japan or like the United States?",
        "code": 'pm.facts.inflation(["United States", "Germany", "Japan"], start=1965, end=1990).plot()',
        "section": "us",
        "minutes": 4,
        "note": "Students answer with a country and a number. Do not explain the difference yet: collect ideas on the board. "
                "The second act gives one explanation, the growth of money.",
    },
    {
        "title": "A pension that nobody raises",
        "text": "Two people retired in 2000, one in the United States and one in Japan. Their pensions never changed.",
        "predict": "In 2025, does the pension in the United States buy 90, 75, or 55 percent of what it bought in 2000? "
                   "And in Japan: less, the same, or more?",
        "do": "Run the cell. Read the price level of 2013 and of 2025, and divide 100 by it.",
        "look": "What must happen to prices so that a fixed pension buys more?",
        "more": "Write **\"Mexico\"** in the place of **\"Japan\"**. What is left there?",
        "code": 'pm.facts.price_level(["United States", "Japan"], start=2000, form="index").plot()',
        "section": "old",
        "minutes": 4,
        "note": "Help with the division: with a price level of 200, the pension buys 100/200, which is a half. "
                "The price level here covers everything that a country produces (the GDP deflator), so it differs a little from consumer prices.",
    },
    {
        "title": "Twice as much money, once",
        "text": "In Islandia, money grows by 5 percent a year, and prices by 2 percent. "
                "One night the central bank doubles all the money. After that, it grows as before.",
        "predict": "In the years after that night, is inflation 2, 4, or 7 percent?",
        "do": "Move the slider **M0** from 100 to 200. Look at the start of the line and at its slope.",
        "look": "What is the difference between more money once and more every year?",
        "more": "Move **M0** back to 100, and **g_M** from 5 to 8. What changes now?",
        "code": 'pm.quantity_theory().plot("price level")',
        "section": "neutral",
        "minutes": 3,
        "note": "The graph has a ratio scale, so a constant rate of inflation is a straight line, and more inflation is a steeper line. "
                "Say this before students start.",
    },
    {
        "title": "Does each peso move faster or slower?",
        "text": "From 1990 to 2022, money in the Philippines (cash and most bank deposits) grew by 13.6 percent a year, "
                "real GDP by 4.3 percent, and prices by 5.5 percent.",
        "predict": "With constant velocity, how much inflation does the theory expect? So did velocity rise, fall, or stay the same?",
        "do": "Run the cell. Move **g_V** until the black line meets the dashed line.",
        "look": "What do people do with their money when velocity changes in this direction?",
        "more": "Write **\"Kenya\"** in the place of **\"Philippines\"**. Which value of **g_V** does Kenya need?",
        "code": 'pm.quantity_theory(country="Philippines").plot("data")',
        "section": "velocity",
        "minutes": 4,
        "note": "The black line is the model, and the dashed line is the average of actual inflation. "
                "Velocity is the number of times that one peso is spent in a year.",
    },
    {
        "title": "A loan before the prices rise",
        "text": "The people of Islandia lend 100 dollars to Harbor Boatworks for one year, at 4 percent. Both sides expect prices to rise by 2 percent. "
                "Then prices rise by 8 percent.",
        "predict": "Who gains, the lenders or the boatyard? Measured in goods, do the lenders earn 4 percent, lose 4 percent, or lose 6 percent?",
        "do": "Move the slider **pi** from 2 to 8.",
        "look": "Nobody broke the contract. Where did the gain of one side come from?",
        "more": "Prices do not rise at all: move **pi** to 0. Who gains now?",
        "code": "pm.fisher(pi_e=2).plot()",
        "section": "gains",
        "minutes": 3,
        "note": "Hint for a quiet room: the lenders get 104 dollars back. What did 100 dollars buy a year ago, and what do 104 dollars buy now?",
    },
    {
        "title": "Two loans to the government",
        "text": "In 1980, the United States paid 11.4 percent for a loan of three months. In 1983, it paid only 8.6 percent.",
        "predict": "Which lenders earned more in goods, those of 1980 or those of 1983? Was the real rate in 1980 above 5 percent, "
                   "between 0 and 5, or below zero?",
        "do": "Run the cell. Point at 1980, and then at 1983.",
        "look": "Why did people lend at the rate of 1980? Think of the inflation that they expected.",
        "more": "Write **\"Japan\"** in the place of **\"United States\"**. What was the real rate there in 1974?",
        "code": 'pm.facts.nominal_and_real_interest_rates("United States", start=1970).plot()',
        "section": "rates",
        "minutes": 4,
        "note": "The rate is the one of Treasury bills, a loan of three months to the government. "
                "Remind the room of the first question: what was inflation in the United States in 1980?",
    },
    {
        "title": "A deficit paid with new money",
        "text": "Nobody lends to the government of Islandia. It pays a deficit of 3 percent of GDP with new money, and inflation is 52 percent. "
                "Then the deficit doubles.",
        "predict": "What is inflation now: about 75, 100, or 250 percent a year?",
        "do": "Move the slider **sigma** from 3 to 6.",
        "look": "The graph has a line with the name *ceiling*. What does it mean for a government that needs even more?",
        "more": "People spend this money faster: move **V** from 12 to 16. What happens to inflation?",
        "code": "pm.seigniorage().plot()",
        "section": "press",
        "minutes": 4,
        "note": "The slider sigma (the letter σ) is the deficit that new money pays, as a share of GDP. Real GDP grows by 3 percent a year. "
                "Money here means cash, the money that the government itself makes.",
    },
    {
        "title": "Two minutes about inflation in one country",
        "text": "Tell the story of inflation in one country, with one graph and one number.",
        "predict": "Take one country, and write what you expect: when was its inflation highest, and did money grow fast in the same years?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Peru"\npm.facts.inflation(country, start=1980).plot()',
                 "pm.facts.money_growth_and_inflation(country=country).plot()",
                 "pm.facts.government_revenue_and_spending(country).plot()"],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "If one year hides all the others, change the year in the first cell, for example to 1992. "
                "The countries of the euro have no numbers of their own for money, so the second cell does not work for them.",
    },
]
