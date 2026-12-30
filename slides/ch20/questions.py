# The questions of the class on Chapter 20. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch20-exchange-rates-and-international-finance.html"

DECK = {
    "label": "Chapter 20",
    "title": "Exchange rates and international finance",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch20/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book. Its money is the dollar, "
             "and Mainland, its neighbor, uses the euro. When the exchange rate E falls, the dollar loses value.",
    # the sections of a chapter have no numbers, so the keys are words
    "sections": {
        "prices": ("The law of one price", "exchange-rates-in-the-long-run-the-law-of-one-price-and-ppp"),
        "yen": ("The dollar, the yen, and the euro", "fig.-1-the-u.s.-exchange-rate-versus-the-yen-and-the-euro"),
        "inflation": ("Inflation in the United States and Japan", "fig.-2-inflation-in-the-united-states-and-japan"),
        "real": ("The real exchange rate of Japan", "fig.-3-the-real-exchange-rate-for-japan"),
        "productivity": ("Why real exchange rates drift", "why-real-exchange-rates-drift-the-balassa-samuelson-effect"),
        "parity": ("Uncovered interest parity", "exchange-rates-in-the-short-run-uncovered-interest-parity"),
        "is": ("The open-economy IS curve", "the-open-economy-is-curve"),
        "asad": ("The open economy in the AS/AD model", "the-open-economy-in-the-asad-model"),
        "peg": ("Fixed exchange rates and the trilemma", "fixed-exchange-rates-and-the-policy-trilemma"),
        "regimes": ("Two centuries of the pound", "fig.-6-the-u.k.-u.s.-exchange-rate"),
        "crises": ("Four currency crises", "fig.-8-depreciations-during-several-currency-crises"),
        "euro": ("The euro crisis", "the-euro-crisis"),
        "bonds": ("Government bonds in Europe", "fig.-9-10-year-government-bond-yields-in-europe"),
        "flows": ("Current accounts in Europe", "fig.-11-current-account-balances-in-europe"),
        "debt": ("Government debt in Europe", "fig.-12-government-debt-in-europe"),
        "wages": ("Unit labor costs in Europe", "fig.-13-unit-labor-costs-in-europe"),
        "output": ("Productivity in the United States and Europe", "fig.-14-total-factor-productivity-in-the-united-states-and-europe"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 1, 3, 4, 5, and 6.** The models of Chapter 20 with the numbers of Islandia, an imaginary country.",
        "**Questions 2 and 8.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015); World Bank, World Development Indicators; Federal Reserve Board, through FRED.",
        "**Question 7.** OECD, Main Economic Indicators, through FRED: government bonds of ten years.",
    ],
}

QUESTIONS = [
    {
        "title": "Prices rise faster at home",
        "text": "Islandia uses the dollar, and Mainland uses the euro. Prices rise by 4 percent a year in Islandia, and by 2 percent in Mainland.",
        "predict": "After 25 years, does the dollar buy more or less foreign money than today? By about how much: 2, 38, or 50 percent?",
        "do": "Move the slider **pi** from 0.02 to 0.04.",
        "look": "The difference is only 2 points a year. Why is the effect so large, and why is it not 50 percent?",
        "more": "Move **pi_w** to 0.04 too. What happens now, and why?",
        "code": 'pm.exchange_rate().plot("long run")',
        "section": "prices",
        "minutes": 3,
        "note": "The exchange rate is the ratio of two price levels, as on the slide before. "
                "Let students say in words which of the two grows faster.",
    },
    {
        "title": "The yen from 1971 to 1995",
        "text": "One yen bought almost four times as many dollars in 1995 as in 1971.",
        "predict": "Which country had more inflation? If only prices counted, how much more would one yen have bought: 30, 130, or 270 percent?",
        "do": "Run the cell. Compare where the data end with where the model ends.",
        "look": "Which part of the rise do prices explain? What else could make a currency strong for 24 years?",
        "more": "Write 1995 and 2023 in the place of the two years. Did the yen follow prices then?",
        "code": 'pm.exchange_rate(country="Japan", start=1971, end=1995).plot("data")',
        "section": "inflation",
        "minutes": 4,
        "note": "The graph shows the value of one yen in dollars, so up means a stronger yen. The figures on the slides show "
                "yen for one dollar, so there up means a stronger dollar. Say this before students start.",
    },
    {
        "title": "A higher interest rate for five years",
        "text": "The central bank of Islandia raises its interest rate from 5 to 6 percent. Investors expect the difference to last five years.",
        "predict": "By how much does the dollar rise today: not at all, by about 1 percent, or by about 5 percent?",
        "do": "Move the slider **i** from 0.05 to 0.06.",
        "look": "After the first day the dollar loses value every year. Why do investors still hold it?",
        "more": "The difference lasts only one year: move **n** to 1. How much does the dollar rise now?",
        "code": 'pm.exchange_rate(n=5).plot("path")',
        "section": "parity",
        "minutes": 4,
        "note": "Hint for a quiet room: a dollar must earn the same in both countries. If it earns one point more every year "
                "for five years, what must it lose on the way?",
    },
    {
        "title": "The central bank slows the economy",
        "text": "The central bank of Islandia raises the real interest rate from 5 to 6 percent. In a closed economy, output would fall by 1 percent.",
        "predict": "Net exports react as much as investment. Does output fall by 0.5, 1, or 2 percent?",
        "do": "Move the slider **R** from 5 to 6, and compare the two lines.",
        "look": "No firm changed its prices. How does the interest rate reach the exporters?",
        "more": "Move **b_nx** to 2, a country that trades more. How much does output fall now?",
        "code": 'pm.open_economy().plot("is curve")',
        "section": "is",
        "minutes": 3,
        "note": "A common wrong answer is that trade does not matter for interest rates. Ask what the last question said "
                "about the dollar.",
    },
    {
        "title": "Interest rates rise abroad",
        "text": "The central bank of Mainland raises its real interest rate from 5 to 7 percent for nine years.",
        "predict": "What happens to output in Islandia in year 1, and in year 10, when the shock is over: a boom, a recession, or nothing?",
        "do": "Move the slider **R_w** from 5 to 7. Then move **year**, the last slider, from 1 to 10.",
        "look": "Who in Islandia gains from the high rate in Mainland? Why does the end cost a recession?",
        "more": "Close the economy: move **b_nx** to 0. What is left of the shock?",
        "code": "pm.open_economy().plot()",
        "section": "asad",
        "minutes": 4,
        "note": "Ask for signs first, and then for numbers. Most students find the boom. Few expect the recession at the end. "
                "The graph is the AS/AD diagram of Chapter 13: remind the room that the central bank raises its rate when inflation is above 2 percent.",
    },
    {
        "title": "A fixed rate under attack",
        "text": "Islandia has a fixed exchange rate, and the interest rate abroad is 5 percent. One day investors expect the dollar to lose 10 percent within a year.",
        "predict": "Which interest rate keeps their money in Islandia: 5, 10, or 17 percent?",
        "do": "Move the slider **fall** from 0 to 0.10.",
        "look": "What can the central bank do if it does not want to pay this rate, and for how long?",
        "more": "Investors expect a loss of 20 percent. Which rate keeps them now?",
        "code": "pm.currency_peg().plot()",
        "section": "peg",
        "minutes": 3,
        "note": "The number is for one year. If investors expect the fall within a month, the yearly rate is far higher.",
    },
    {
        "title": "Three governments, one currency",
        "text": "In 1995, Italy and Spain paid 4 to 6 points more than Germany for a loan of ten years. In 1999, all three began to use the euro.",
        "predict": "What happened to the difference after 1999, and after 2008? Draw a small sketch.",
        "do": "Run the cell. Point at the year 2000, and then at the end of 2011.",
        "look": "One currency, and one central bank. What does the difference still measure after 1999?",
        "more": "Write **\"Greece\"** in the list. How high was its rate in February 2012?",
        "code": 'pm.facts.government_bond_rates(["Germany", "Italy", "Spain"], start=1995).plot()',
        "section": "bonds",
        "minutes": 3,
        "note": "Before the euro, a part of the difference was expected inflation. Ask what happens to that part when there is one currency.",
    },
    {
        "title": "Two minutes about one currency",
        "text": "Tell the story of one currency since the year 2000, with one graph and one number.",
        "predict": "Take one country, and write what you expect: did its currency lose value against the US dollar, and did prices rise faster than in the United States?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. In the first one, up means a stronger currency, and in the last one a weaker one. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Peru"\npm.exchange_rate(country=country).plot("data")',
                 'pm.purchasing_power(country=country).plot("data")',
                 "pm.facts.currency_value(country, start=2000).plot()"],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The United States does not work, because it is the other country of every graph. "
                "Countries that use the US dollar, such as Ecuador, have nothing to show in the last graph.",
    },
]
