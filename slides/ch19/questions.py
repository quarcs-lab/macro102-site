# The questions of the class on Chapter 19. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch19-international-trade.html"

DECK = {
    "label": "Chapter 19",
    "title": "International trade",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch19/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book, and Mainland is its neighbor. The North and the South are two more "
             "imaginary countries: they make apples and computers. China, Germany, Spain, and all other countries here are real.",
    # words as keys
    "sections": {
        "trade": ("The trade balance and national income", "the-trade-balance-and-the-national-income-identity"),
        "saving": ("Saving, investment and the trade balance", "saving-investment-and-the-trade-balance"),
        "assets": ("Net foreign assets and the budget constraint", "net-foreign-assets-and-the-intertemporal-budget-constraint"),
        "exchange": ("Gains from exchange", "gains-from-exchange-two-islands-two-goods"),
        "time": ("Trade across time", "trade-across-time-oddtopia-and-eventopia"),
        "north": ("Comparative advantage: the North and the South", "comparative-advantage-the-north-and-the-south"),
        "migration": ("Free migration", "free-migration-moving-workers-instead-of-goods"),
        "shares": ("Exports and imports of the United States", "fig.-1-u.s.-import-and-export-shares-of-gdp"),
        "open": ("How open is each economy?", "beyond-the-united-states-how-open-is-each-economy"),
        "balance": ("The trade balance of the United States", "fig.-2-the-u.s.-trade-balance-as-a-share-of-gdp"),
        "world": ("The trade balance around the world", "fig.-3-the-trade-balance-around-the-world"),
        "map": ("The whole world on a map", "the-whole-world-on-a-map"),
        "growers": ("The trade balance in rapidly growing countries", "fig.-4-the-trade-balance-in-rapidly-growing-countries"),
        "borrow": ("Do fast-growing economies borrow?", "beyond-the-textbooks-five-do-fast-growing-economies-borrow"),
        "twins": ("The twin deficits", "fig.-5-u.s.-investment-budget-deficit-and-trade-deficit"),
        "abroad": ("Twin deficits in other countries", "beyond-the-united-states-twin-deficits-in-other-countries"),
        "debt": ("The foreign debt of the United States", "fig.-6-net-international-investment-position-of-the-united-states"),
        "creditors": ("Creditors and debtors around the world", "beyond-the-united-states-creditors-and-debtors-around-the-world"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 1 and 8.** World Bank, World Development Indicators; for net foreign assets, the External Wealth of Nations database (Lane and Milesi-Ferretti 2018).",
        "**Question 2.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015).",
        "**Questions 3, 4, 5, and 7.** The models of Chapter 19 with imaginary countries.",
        "**Question 6.** World Bank, World Development Indicators; IMF, World Economic Outlook.",
    ],
}

QUESTIONS = [
    {
        "title": "The exports of China",
        "text": "In 2000, China sold 21 percent of its GDP to other countries. Only six years later, it sold 36 percent.",
        "predict": "Which part of its GDP did China sell abroad in 2025: 21, 36, or 50 percent?",
        "do": "Run the cell. Compare 2006 with the last year.",
        "look": "Did China sell fewer goods to the world in 2025 than in 2006? What do you need to know to answer?",
        "more": "Write **\"Vietnam\"** in the place of **\"China\"**. What is different?",
        "code": 'pm.facts.exports_and_imports("China", start=2000).plot()',
        "section": "open",
        "minutes": 3.5,
        "note": "The graph shows exports and imports. The question is about exports. A share has two parts, the sales abroad and GDP: "
                "give this hint only if the room is quiet.",
    },
    {
        "title": "The other side of a deficit",
        "text": "In 2005, Germany had a trade surplus of 9.1 percent of its own GDP, and China one of 4.4 percent. All numbers use international prices, the same for every country.",
        "predict": "As a part of U.S. GDP, which surplus was larger? With Japan, did they cover a quarter, three quarters, or all of the U.S. deficit?",
        "do": "Compare the two bars of each country. Then write 2023 in the place of 2005.",
        "look": "Why do the two bars of one country tell different stories?",
        "more": "Write 2000. Which country had the largest surplus then?",
        "code": 'pm.facts.trade_balance(["United States", "China", "Germany", "Japan"], year=2005,\n'
                '                       measure=["international prices", "GDP of the United States"]).plot()',
        "section": "world",
        "minutes": 3.5,
        "note": "The bars in percent of the GDP of the United States have one common unit, so students can add them. "
                "The Penn World Table uses international prices. Its deficit for the United States in 2005, 8.0 percent, is larger than the one in national prices.",
    },
    {
        "title": "A tax cut that nobody spends",
        "text": "The government of Islandia lowers taxes by 5, from 12 to 7. Its own purchases stay the same. Households do not change their consumption.",
        "predict": "The trade deficit is 5 today. Does it grow to 10, stay at 5, or fall to 0?",
        "do": "Move the slider **T** from 12 to 7.",
        "look": "The government has a larger deficit now. Who lends the money?",
        "more": "Now households spend the tax cut: move **C** from 70 to 75. What happens to the trade deficit?",
        "code": "pm.saving_and_investment().plot()",
        "section": "saving",
        "minutes": 3,
        "note": "This is the economy of the table on the slide before. Hint: what do households do with 5 more, if they do not spend them?",
    },
    {
        "title": "Three hundred new workers in the South",
        "text": "The North has 100 workers and makes computers. The South has 400 workers and makes apples. Now 300 more workers join the South.",
        "predict": "Who has more to consume after this: each person in the North, each person in the South, or both?",
        "do": "Move the slider **L_s**, the workers of the South, from 400 to 700.",
        "look": "What happens to the price of a computer? Who sells computers, and who buys them?",
        "more": "Move **L_s** to 800. What is left of the gain of the South?",
        "code": "pm.trade().plot()",
        "section": "north",
        "minutes": 4,
        "note": "The question is about each person, not about the whole country. Hint: more workers in the South grow more apples. "
                "What happens to the value of one apple?",
    },
    {
        "title": "Better computer factories in the North",
        "text": "Each worker in the North now makes 24 computers a year, and not 16. In the South, nothing changes.",
        "predict": "Who has more computers after this: only the people of the North, both sides by the same percent, or mostly the North?",
        "do": "Move the slider **z_n** from 16 to 24.",
        "look": "What happens to the price of a computer? Who makes computers, and who buys them?",
        "more": "Move **z_n** back to 16. Then the South learns to make computers: move **z_s** from 2 to 4. Why does its gain from trade disappear?",
        "code": "pm.trade().plot()",
        "section": "north",
        "minutes": 3,
        "note": "Let students compare the bars of computers only. Apples do not change.",
    },
    {
        "title": "Spain before and after 2008",
        "text": "In 2007, the government of Spain had no deficit. It had a surplus of 1.9 percent of GDP. In 2013, it had a deficit of 7.5 percent.",
        "predict": "If deficits are twins, what was the trade balance in 2007 and in 2013? Write surplus or deficit for each year.",
        "do": "Run the cell. Read the lines in 2007 and in 2013.",
        "look": "Look at the third line. Who can lend or borrow abroad, apart from the government?",
        "more": "Write **\"Greece\"** in the place of **\"Spain\"**. Who borrowed there in 2007?",
        "code": 'pm.facts.budget_and_trade_deficits("Spain", start=2000, end=2015,\n'
                '                                   measure=["budget deficit", "trade deficit", "investment"]).plot()',
        "section": "abroad",
        "minutes": 3.5,
        "note": "In this graph a deficit is above zero, and a surplus is below zero. Say this before students start.",
    },
    {
        "title": "Lenders ask for interest",
        "text": "Islandia has a trade deficit of 3 percent of GDP every year, and GDP grows by 4 percent. Without interest, its foreign debt comes to rest at 78 percent of GDP.",
        "predict": "Now lenders ask for 2 percent interest. Where does the debt come to rest: at 80, 100, or 156 percent?",
        "do": "Move the slider **r** from 0 to 0.02. Read the steady state above the graph.",
        "look": "Two percent looks small. Is its effect small too? Why, or why not?",
        "more": "Move **r** to 0.05, above the growth rate. What happens now?",
        "code": "pm.foreign_debt().plot()",
        "section": "assets",
        "minutes": 3.5,
        "note": "The graph shows net foreign assets, so a debt is below zero, and 1 means 100 percent of GDP. The steady state is the level at which the line comes to rest. "
                "The line shows 60 years, and it is not there yet at the end.",
    },
    {
        "title": "Two minutes about one country",
        "text": "Tell the story of one country and its trade with the world, with one graph and one number.",
        "predict": "Take one country, and write what you expect: does it sell more than it buys, and does it own more abroad than it owes?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and what you do not know yet. Do the years with deficits fit the foreign debt?",
        "open": True,
        "code": ['country = "Thailand"\npm.facts.trade_balance(country).plot()',
                 "pm.facts.net_foreign_assets(country).plot()",
                 "pm.facts.exports_and_imports(country).plot()"],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "Ask each of them for a country that is not on the slides.",
    },
]
