# The questions of the class on Chapter 2. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch02-measuring-the-macroeconomy.html"

DECK = {
    "label": "Chapter 2",
    "title": "Measuring the macroeconomy",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch02/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Most questions of this class are about real countries. "
             "Question 4 is about Islandia, the imaginary island country of the book, and Mainland, its neighbor.",
    # the sections of a chapter have no numbers, so the keys are words
    "sections": {
        "buyers": ("Who buys GDP", "fig.-1-composition-of-u.s.-gdp"),
        "world": ("The same accounts for other countries", "the-same-accounts-for-other-countries"),
        "mix": ("Expenditure shares since 1970", "fig.-2-expenditure-shares-of-u.s.-gdp"),
        "labor": ("The labor share", "fig.-3-labors-share-of-gdp"),
        "income": ("The income approach", "key-numbers-table-2.2-the-income-approach"),
        "level": ("The level of prices", "fig.-4-the-level-of-the-gdp-deflator"),
        "inflation": ("The inflation rate", "fig.-5-the-annual-inflation-rate-using-the-gdp-deflator"),
        "three": ("Production, expenditure and income", "production-expenditure-and-income"),
        "real": ("Real GDP", "real-gdp-quantity-indexes-and-chain-weighting"),
        "split": ("Price indexes and inflation", "price-indexes-and-inflation"),
        "countries": ("Exchange rates and purchasing power", "comparing-countries-exchange-rates-and-purchasing-power-parity"),
        "problems": ("Practice problems", "conceptual-problems"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 1 and 3.** World Bank, World Development Indicators.",
        "**Questions 2, 6, and 7.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015). "
        "The number of jobs in Ireland: Central Statistics Office of Ireland (2016).",
        "**Question 4.** The model of Chapter 2 with the numbers of Islandia, an imaginary country.",
        "**Questions 5 and 8.** World Bank, World Development Indicators, for prices and the parts of GDP; Penn World Table 11.0 for real GDP.",
    ],
}

QUESTIONS = [
    {
        "title": "What households buy in China",
        "text": "In the United States, households buy about two thirds of GDP. Firms, the government, and foreigners buy the rest.",
        "predict": "How much of the GDP of China do households buy: 40, 55, or 70 percent? Who is the next largest buyer?",
        "do": "Run the cell. Look at the newest year.",
        "look": "Which buyer is much larger in China than in the United States? What does the country give up today, and what can it get later?",
        "more": "Choose **Japan** in the list *Find a country*. Is it closer to China, or to the United States?",
        "code": 'pm.gdp_expenditure(country="China").plot("data")',
        "section": "world",
        "minutes": 4,
        "note": "Collect the three guesses by show of hands before students run the cell. "
                "The graph has the definitions of the World Bank: the investment of the government counts as investment, "
                "and not as government purchases. The figures of the United States on the slides use the other definition.",
    },
    {
        "title": "Workers in two countries",
        "text": "In 1970, workers in the United States earned about 65 percent of GDP. In South Korea they earned about 42 percent.",
        "predict": "Since then, what happened to this gap of 23 points: did it grow, stay the same, or almost close? Draw the two lines.",
        "do": "Run the cell. Compare the first year with the last one.",
        "look": "Did one line move, or both? What can change the part of GDP that goes to workers?",
        "more": "Write **\"Germany\"** in place of \"South Korea\". Which of the two countries does its line look like?",
        "code": 'pm.facts.labor_share(["United States", "South Korea"], start=1970).plot()',
        "section": "labor",
        "minutes": 4,
        "note": "The numbers for the United States are a few points lower than in the next figure, because the Penn World Table counts the "
                "self-employed in another way. The data for South Korea end in 2022, and the data for Germany begin in 1980. "
                "A common wrong answer is that the share must be the same in all countries, because a textbook rule says two thirds.",
    },
    {
        "title": "Thirty-five years of prices in Japan",
        "text": "The price level of the United States was 100 in 1990, and 217 in 2025. The price level of Japan was 100 in 1990 too.",
        "predict": "Where was Japan in 2025: at 60, 106, or 160? Was it ever below 100?",
        "do": "Run the cell. Find the lowest point of Japan.",
        "look": "If prices fall year after year, who gains and who loses: a family with savings, or a family with a loan?",
        "more": "Write **\"Turkey\"** as a third name in the list. What happens to the other two lines, and why?",
        "code": 'pm.facts.price_level(["United States", "Japan"], start=1990, form="index").plot()',
        "section": "level",
        "minutes": 4,
        "note": "Ask who has lived in Japan, and what they remember about prices. The surprise is how long prices fell. "
                "With Turkey in the graph, the other two lines look flat. This prepares the slide on the ratio scale.",
    },
    {
        "title": "A boat from Mainland",
        "text": "Islandia is the imaginary country of the book, and Mainland is its neighbor. The GDP of Islandia is 100. "
                "A family there buys a new boat from Mainland for 5.",
        "predict": "Does the GDP of Islandia rise to 105, stay at 100, or fall to 95?",
        "do": "Move the slider **C** from 70 to 75. Then move **NX** from −5 to −10.",
        "look": "What does each of the two steps count? Why does this purchase need both?",
        "more": "The government of Islandia pays a pension of 5. Which slider moves?",
        "code": "pm.gdp_expenditure().plot()",
        "section": "three",
        "minutes": 3,
        "note": "The two steps are one event. Ask students to say both changes in words before they move the second slider. "
                "The text above the graph has its own small question about NX, which students can try at the end.",
    },
    {
        "title": "Japan and its GDP in yen",
        "text": "In yen, the GDP of Japan was almost the same in 1994 and in 2013. The price level fell by 16 percent.",
        "predict": "Did Japan produce 16 percent less in 2013 than in 1994, the same, or 18 percent more?",
        "do": "Run both cells: first prices, then output.",
        "look": "Multiply the two last numbers. What do you find? What does a newspaper miss if it reports only GDP in yen?",
        "more": "Write **\"Italy\"** in place of \"Japan\". Did prices also hide the growth of output there?",
        "code": ['country = "Japan"\npm.facts.price_level(country, start=1994, end=2013, form="index").plot()',
                 'pm.facts.real_output(country, start=1994, end=2013, form="index").plot()'],
        "section": "split",
        "minutes": 4,
        "note": "Hint for a quiet room: write nominal GDP = P times real GDP on the board, and put an arrow under each letter. "
                "The identity gives the answer before students see any graph.",
    },
    {
        "title": "The same basket in three countries",
        "text": "In 2023, a basket of goods and services cost 100 dollars in the United States. "
                "Change dollars into other money, and buy it abroad.",
        "predict": "The basket costs 25, 69, and 101 dollars. Which number belongs to India, to Japan, and to Switzerland?",
        "do": "Run the cell. The number 1 is the cost in the United States.",
        "look": "A phone can cross a border, and a haircut cannot. How does this explain the three numbers?",
        "more": "Add **\"Bolivia\"** to the list, or a country that you know. Did you expect this number?",
        "code": 'pm.facts.real_exchange_rate(["India", "Japan", "Switzerland"], year=2023).plot()',
        "section": "countries",
        "minutes": 4,
        "note": "The title of the graph says real exchange rate. Tell the room that this is the price of the same goods, compared with "
                "the United States. Chapter 20 explains the name.",
    },
    {
        "title": "One year in Ireland",
        "text": "In 2015, the number of people with a job in Ireland grew by 2.3 percent.",
        "predict": "How much did real GDP grow in the same year: 2, 8, or 25 percent?",
        "do": "Run the cell, and find the year 2015.",
        "look": "Did the people of Ireland become richer by the same percentage? What else can raise the GDP of a small country?",
        "more": "Write **\"Switzerland\"** in place of \"Ireland\". What was its best year?",
        "code": 'pm.facts.real_output("Ireland", start=2005, form="growth").plot()',
        "section": "problems",
        "minutes": 3,
        "note": "Collect the explanations and do not judge them yet: the next slide has the one of the "
                "statistical office.",
    },
    {
        "title": "Two minutes about one country",
        "text": "You work in the statistical office of a country. Describe its economy with one graph and one number.",
        "predict": "Take one country, and write what you expect: which part of GDP do households buy, and did prices double since the year 2000?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and one thing that your number does not measure.",
        "open": True,
        "code": ['country = "Peru"\npm.gdp_expenditure(country=country).plot("data")',
                 'pm.facts.price_level(country, start=2000, form="index").plot()',
                 "pm.country_profile(country).plot()"],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The third graph compares GDP per person with the United States, so do not choose the United States. "
                "The first cell has no data for a few countries, such as Nigeria, Jamaica, Myanmar, and Taiwan: there, begin with the second cell.",
    },
]
