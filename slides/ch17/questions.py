# The questions of the class on Chapter 17. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch17-investment.html"

DECK = {
    "label": "Chapter 17",
    "title": "Investment",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch17/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book, and Harbor Boatworks is its boat builder. "
             "Investment means spending on new capital: buildings and machines, houses, and stocks of goods. "
             "Stocks of goods are inventories, and not shares of firms.",
    # the figures of the chapter have no section numbers, so the keys are words
    "sections": {
        "cost": ("Investment and the user cost of capital", "investment-and-the-user-cost-of-capital"),
        "firm": ("How much should a firm invest?", "fig.-1-how-much-should-a-firm-invest"),
        "taxcost": ("Taxes and the user cost", "taxes-and-the-user-cost"),
        "tax": ("An increase in the corporate income tax", "fig.-2-an-increase-in-the-corporate-income-tax"),
        "rates": ("Corporate taxes across countries", "key-numbers-table-17.1-corporate-taxes-across-countries"),
        "desired": ("From desired capital to investment", "from-desired-capital-to-investment"),
        "share": ("The stock market: pricing a share", "the-stock-market-pricing-a-share"),
        "ratio": ("The price-earnings ratio in the stock market", "fig.-3-the-price-earnings-ratio-in-the-stock-market"),
        "q": ("The stock market and investment", "tobins-q-the-stock-market-and-investment"),
        "house": ("The arbitrage equation for a house", "housing-the-arbitrage-equation-for-a-house"),
        "leverage": ("House prices and leverage", "key-numbers-house-prices-and-leverage"),
        "parts": ("Components of private investment", "fig.-4-components-of-private-investment-as-a-share-of-gdp"),
        "slumps": ("Which part of investment falls in a recession?", "key-numbers-which-part-of-investment-falls-in-a-recession"),
        "world": ("Investment in 35 countries", "beyond-the-united-states-investment-in-35-countries"),
        "problems": ("Practice problems", "practice-problems"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 1 and 2.** U.S. Bureau of Economic Analysis, through FRED; OECD Data Explorer, national accounts.",
        "**Questions 3, 4, 5, and 6.** The models of Chapter 17 with the numbers of Islandia, an imaginary country.",
        "**Question 7.** Robert Shiller, home price data, and S&P CoreLogic Case-Shiller index. Other countries: Bank for International Settlements, residential property prices.",
        "**Question 8.** OECD Data Explorer, national accounts and share prices; Bank for International Settlements, residential property prices.",
    ],
}

QUESTIONS = [
    {
        "title": "Two recessions in the United States",
        "text": "U.S. private investment fell by about 2 points of GDP from 2000 to 2002, and by about 6 points from 2006 to 2009.",
        "predict": "Which part fell the most in each recession: buildings and machines, houses, or stocks of goods (inventories)?",
        "do": "Run the cell. Read each line in 2000 and in 2002. Then do the same for 2006 and 2009.",
        "look": "Think of the years just before each recession. What had people bought too much of?",
        "more": "Compare 1979 with 1982, when interest rates were very high. Which part fell then?",
        "code": 'pm.facts.investment_by_type("United States").plot()',
        "section": "parts",
        "minutes": 4,
        "note": "Point at the line \"Changes of stocks\": these are goods that firms made and did not sell yet. "
                "Many students remember the housing crisis and give the same answer twice. Do not correct them before they run the cell.",
    },
    {
        "title": "A country without a housing boom",
        "text": "Germany had no housing boom before 2008. In 2009, the whole world was in a recession.",
        "predict": "What did private investment in Germany do from 2008 to 2009: stay the same, fall by about 3 points of GDP, or fall by about 6 points?",
        "do": "Run the cell. Compare 2008 with 2009 on each line.",
        "look": "Which part did not fall? How did the recession come to the firms?",
        "more": "Write **\"Ireland\"** in the place of Germany. How much did houses lose from 2006 to 2011?",
        "code": 'pm.facts.investment_by_type("Germany", start=2000).plot()',
        "section": "world",
        "minutes": 3,
        "note": "Hint for a quiet room: Germany sells machines and cars to the rest of the world. "
                "The text above the graph gives only the first and the last year.",
    },
    {
        "title": "The interest rate more than doubles",
        "text": "Harbor Boatworks in Islandia has all the machines that it wants. Then the interest rate rises from 2 to 5 percent.",
        "predict": "By how much does the capital that the firm wants fall: by about 10, 33, or 60 percent?",
        "do": "Move the slider **R** from 0.02 to 0.05. Read the desired capital.",
        "look": "The interest rate is two and a half times as high. Why does the user cost rise by much less?",
        "more": "Move **R** down to 0.01. How large is the gain in capital?",
        "code": "pm.investment().plot()",
        "section": "firm",
        "minutes": 3,
        "note": "Say who is who: Islandia is an imaginary island, and Harbor Boatworks builds its fishing boats. "
                "The falling curve is what one more unit of capital produces (MPK). The flat line is the user cost. At the start the firm wants a capital of 1.",
    },
    {
        "title": "Machines will soon be more expensive",
        "text": "Islandia announces a tariff, a tax on imports, for next year. So firms expect the price of machines to rise by 3 percent during this year.",
        "predict": "How many machines do firms want this year: fewer than before, the same number, or more?",
        "do": "Move the slider **gpk**, the growth of the price of capital, from 0 to 0.03.",
        "look": "What does the owner of a machine gain while its price rises?",
        "more": "The price of a computer falls every year. Move **gpk** to -0.04. How many does the firm want?",
        "code": "pm.investment().plot()",
        "section": "cost",
        "minutes": 3,
        "note": "The sentence above the graph asks about the interest rate. It belongs to the question before, so tell students to leave R at 0.02. "
                "Many say \"fewer, because machines are expensive\". Ask when they are expensive: today, or next year?",
    },
    {
        "title": "The United States cuts its tax on profits",
        "text": "In 2018, the U.S. tax rate on the profits of firms fell from 35 to 21 percent. Islandia does the same.",
        "predict": "By how much does desired capital rise: by about 14, 22, or 34 percent?",
        "do": "Move the slider **tau** from 0.35 to 0.21. Divide the new desired capital by the old one.",
        "look": "Which line moves? Why does capital change by more than the user cost?",
        "more": "Move **tau** to 0. How much capital did the first tax of 35 percent cost?",
        "code": "pm.investment(tau=0.35).plot()",
        "section": "tax",
        "minutes": 3,
        "note": "The start of this graph is the economy with the tax of 35 percent, so its desired capital is not 1 but 0.52. "
                "The three numbers of the prediction are the fall of the tax rate in points, the rise of the share that firms keep, and the true answer.",
    },
    {
        "title": "What must the buyers of shares believe?",
        "text": "U.S. shares cost about 40 years of earnings. In the model, firms pay half of their earnings as dividends. With R = 5 and g = 2 percent, the ratio is about 17.",
        "predict": "Which gap between R and g gives a ratio of 40: about 2, 1.25, or 0.5 points?",
        "do": "Move **g** to 0.03. Then lower **R** step by step until the ratio is close to 40.",
        "look": "What does a small piece of bad news do to such a price?",
        "more": "From there, raise **R** by 0.01. How far does the ratio fall?",
        "code": 'pm.stock_price(g=0.02).plot("price earnings")',
        "section": "ratio",
        "minutes": 4,
        "note": "The sentence above the graph asks for a ratio of 25. Tell students that we look for 40, and that 25 comes on the way. "
                "The sliders move in steps of 0.1 points, so nobody hits 40 exactly. Close is enough.",
    },
    {
        "title": "Interest rates rise, and house prices?",
        "text": "From 2021 to 2023, real interest rates in the United States rose by 2.6 points. In our model, this lowers the price of a house by 39 percent.",
        "predict": "What did real house prices do: fall by about 40 percent, fall by about 10 percent, or rise?",
        "do": "Run the cell. Compare the middle of 2021 with the middle of 2023.",
        "look": "Many owners had a cheap loan with a fixed rate. Would you sell such a house?",
        "more": "Write **\"Germany\",** in front of the word start. What happened there?",
        "code": "pm.facts.house_prices(start=2015).plot()",
        "section": "house",
        "minutes": 3,
        "note": "The prices are real: inflation is taken out. The number 39 percent comes from the house of the slides, with a rent of 6,000 dollars a year.",
    },
    {
        "title": "Two minutes about one country",
        "text": "When did one country invest a lot, and when did it stop? Tell it with one graph and one number.",
        "predict": "Take one country, and write what you expect: when was its last boom, and was it a boom of machines, of houses, or of shares?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and one reason: interest rates, taxes, or what people expected. Then write what you do not know yet.",
        "open": True,
        "code": ['country = "Colombia"\npm.facts.investment_by_type(country).plot()',
                 "pm.facts.house_prices(country, start=2000).plot()",
                 "pm.facts.share_prices(country, start=2000).plot()"],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "All three cells work for 34 countries, among them Australia, Brazil, Canada, France, Greece, Italy, Japan, Mexico, South Africa, South Korea, and Sweden. "
                "Chile, China, India, Indonesia, Spain, and Turkey have house prices and share prices, but no private investment by type. Bolivia has only the first graph.",
    },
]
