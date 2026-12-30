# The questions of the class on Appendix J. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/appJ-balance-of-payments-and-exchange-rates.html"

DECK = {
    "label": "Appendix J",
    "title": "Balance of payments and exchange rates",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/appJ/",
    "library": "13448c6737304099c7f7687736841f01fbf9449f",   # pymacro102 with Appendices J and K
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book. Its money is the dollar, "
             "and Mainland, its neighbor, uses the euro.",
    "sections": {
        "J.1": ("Why can a country run out of foreign money?", "j.1-why-can-a-country-run-out-of-foreign-money"),
        "J.2": ("A first look at reserves", "j.2-setup-and-a-first-look-at-reserves"),
        "J.3": ("The accounts and their signs", "j.3-the-accounts-and-their-signs"),
        "J.4": ("What drives a current account deficit?", "j.4-what-drives-a-current-account-deficit"),
        "J.5": ("When is a deficit dangerous?", "j.5-when-is-a-deficit-dangerous"),
        "J.6": ("Two ways to quote an exchange rate", "j.6-two-ways-to-quote-an-exchange-rate"),
        "J.7": ("Reserves, money, and the exchange rate", "j.7-reserves-money-and-the-exchange-rate"),
        "J.8": ("From a free float to a common currency", "j.8-from-a-free-float-to-a-common-currency"),
        "J.9": ("Fixed or flexible?", "j.9-fixed-or-flexible"),
        "J.10": ("Go further", "j.10-go-further"),
    },
    "sources": [
        "**Questions 1, 3, 5, 6, and 7.** The models of Appendix J with the numbers of Islandia, an imaginary country.",
        "**Questions 2 and 8.** World Bank, World Development Indicators: balance of payments, reserves, and short-term foreign debt.",
        "**Question 4.** World Bank for 1981. For 1996, Corsetti, Pesenti, and Roubini (1998), "
        "[What caused the Asian currency and financial crisis?](https://ideas.repec.org/p/bdi/wptemi/td_343_98.html), Table 36.",
    ],
}

QUESTIONS = [
    {
        "title": "A foreign firm buys a factory",
        "text": "A firm from Mainland pays 50 million dollars for a factory in Islandia.",
        "predict": "Does the current account of Islandia change? Does the total of its financial account change?",
        "do": "The graph shows the first 5 transactions. Move the slider **transactions** from 5 to 6, the factory.",
        "look": "Which sums stay the same, and why?",
        "more": "Move the slider to 7, a loan that is forgiven, and then to 8, when the central bank buys euros. Which one changes the sums?",
        "code": "pm.balance_of_payments(transactions=5).plot()",
        "section": "J.3",
        "minutes": 3,
        "note": "Many students may say that the financial account rises by 50, because money came in. "
                "Let them commit before anybody moves the slider.",
    },
    {
        "title": "The year in which Mexico could not pay",
        "text": "In 1982 Mexico sold more goods and services to other countries than it bought from them.",
        "predict": "Did Mexico still have a current account deficit? Write yes or no, and a reason.",
        "do": "Run the cell. Add goods, services, income, and transfers.",
        "look": "Which item turns the surplus of trade into a deficit? Reserves fell by more than the deficit. Where could the rest have gone?",
        "more": "Write another country and another year in the cell. What paid for its deficit?",
        "code": 'pm.facts.balance_of_payments("Mexico", year=1982).plot()',
        "section": "J.3",
        "minutes": 4,
        "note": "On August 12, 1982, Mexico told its creditors that it could not pay the principal of its debts "
                "(Boughton 2001, p. 290). The debt crisis of Latin America had begun.",
    },
    {
        "title": "A tax cut that households spend",
        "text": "The government of Islandia cuts taxes by 3 percent of GDP, and households spend all of it.",
        "predict": "The current account starts at −1 percent of GDP, and the real exchange rate at 100. Where do both end?",
        "do": "Move the slider **deficit** from 0 to 3.",
        "look": "Nobody taxed the exporters. Why do they sell less?",
        "more": "Which change of the budget brings the current account to zero?",
        "code": "pm.current_account(deficit=0).plot()",
        "section": "J.4",
        "minutes": 4,
        "note": "Let students use the numbers of the two previous slides. Saving falls by 3 and investment does not move.",
    },
    {
        "title": "Debts that are due within a year",
        "text": "Nine countries of Latin America and East Asia fell into crisis in 1982 or in 1997.",
        "predict": "One year before, in how many of the nine were the debts due within a year larger than the reserves?",
        "do": "Run the cell and count the bars above 100, first without gold and then with gold.",
        "look": "For which country does gold change the answer? Which countries passed the test and still had a crisis?",
        "more": "Write a country between the brackets, as in **(\"Peru\")**. In which years was it above 100?",
        "code": "pm.facts.short_term_debt_and_reserves().plot()",
        "section": "J.5",
        "minutes": 4,
        "note": "Latin America fell into crisis in 1982 and East Asia in 1997. The figure shows 1981 and 1996. "
                "Ask which countries students expect above 100 percent.",
    },
    {
        "title": "Foreign demand for boats falls",
        "text": "Mainland orders fewer boats, so demand for the dollar of Islandia falls by 20 million a day.",
        "predict": "One dollar costs 0.92 euros. With a flexible rate, what adjusts? With a fixed rate, how many days do reserves of 1,840 million euros last?",
        "do": "Run the cell. Then move the slider **fall** to 10 and to 40.",
        "look": "Who feels the recession of Mainland with a flexible rate, and what hides it for a while with a fixed one?",
        "more": "The bank wants to lose at most 460 million euros. For how many days can it hold the rate?",
        "code": "pm.currency_market(fall=20).plot()",
        "section": "J.6",
        "minutes": 4,
        "note": "Buyers of dollars are Mainlanders who want boats, holidays, or bonds of Islandia. "
                "Give students one minute for the division: 20 million dollars a day times 0.92.",
    },
    {
        "title": "Credit that grows every year",
        "text": "Islandia has a fixed rate. Money stays at 100. Credit starts at 40 and grows by 15 percent a year, and reserves start at 60.",
        "predict": "After about how many years are the reserves gone: 4, 6, 10, or 15?",
        "do": "Run the cell. Then move the slider **g_DC** to 0.05 and to 0.25.",
        "look": "Does slower credit save the fixed rate, or does it only move the date?",
        "more": "The reserves should last ten years. How fast may credit grow?",
        "code": "pm.reserves_and_credit(g_DC=0.15).plot()",
        "section": "J.7",
        "minutes": 4,
        "note": "A quick way to think: credit must grow from 40 to 100, a factor of 2.5.",
    },
    {
        "title": "Which regime loses less?",
        "text": "Bad harvests hit Islandia. A regime loses when inflation is high, and when output is far from its goal.",
        "predict": "For a small shock of 1 percent, which regime loses less, fixed or flexible? And for a large one of 6 percent?",
        "do": "Move the slider **shock** from 1 to 6.",
        "look": "At which size do the two regimes lose the same? Why does the answer change there?",
        "more": "People trust the central bank more: move **k** from 4 to 2. Which regime is better now?",
        "code": "pm.exchange_rate_regime(shock=1).plot()",
        "section": "J.9",
        "minutes": 4,
        "note": "The temptation to surprise people with inflation costs the same at every size of the shock. "
                "The answer to a shock is worth more when the shock is large.",
    },
    {
        "title": "Two minutes about one country",
        "text": "Tell the story of the foreign money of one country, with one graph and one number.",
        "predict": "Take one country, and write what you expect: has it more or less foreign money than ten years ago?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Peru"\npm.facts.international_reserves(country).plot()',
                 "pm.facts.balance_of_payments(country).plot()",
                 "pm.facts.short_term_debt_and_reserves(country).plot()"],
        "section": "J.9",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, "
                "two minutes each. For rich countries the third graph does not exist, because the World Bank reports "
                "short-term debt only for low- and middle-income countries. Students then use the first two.",
    },
]
