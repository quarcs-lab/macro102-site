# The questions of the two classes on Appendix K. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/appK-the-mundell-fleming-model-and-exchange-rate-crises.html"

DECK = {
    "label": "Appendix K",
    "title": "The Mundell-Fleming model and exchange rate crises",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/appK/",
    "library": "13448c6737304099c7f7687736841f01fbf9449f",   # pymacro102 with Appendices J and K
    "minutes": 90,
    "intro": "Questions 1 to 8 belong to the first class, and questions 9 to 14 to the second one. "
             "Islandia is the imaginary country of the book. Its money is the dollar, "
             "and a negative change of the exchange rate means that the dollar loses value.",
    "sections": {
        "K.1": ("Why learn a classical model?", "k.1-why-learn-a-classical-model"),
        "K.3": ("The goods market", "k.3-the-goods-market"),
        "K.4": ("The money market", "k.4-the-money-market"),
        "K.5": ("Output and the interest rate", "k.5-output-and-the-interest-rate"),
        "K.6": ("External balance", "k.6-external-balance-and-the-mobility-of-capital"),
        "K.7": ("A fixed exchange rate", "k.7-a-fixed-exchange-rate"),
        "K.8": ("A flexible exchange rate", "k.8-a-flexible-exchange-rate"),
        "K.9": ("Which policy, which shock, which regime?", "k.9-which-policy-which-shock-which-regime"),
        "K.10": ("What people expect", "k.10-what-people-expect"),
        "K.11": ("One model, four changes", "k.11-one-model-four-changes"),
        "K.12": ("Reserves run out", "k.12-reserves-run-out"),
        "K.13": ("Defend or quit", "k.13-defend-or-quit"),
        "K.14": ("Lending stops", "k.14-lending-stops"),
        "K.15": ("Debts in foreign money", "k.15-debts-in-foreign-money"),
        "K.16": ("Latin America in 1982", "k.16-latin-america-in-1982"),
        "K.17": ("Mexico in 1994", "k.17-mexico-in-1994"),
        "K.18": ("East Asia in 1997", "k.18-east-asia-in-1997"),
        "K.19": ("Argentina from 1991 to 2002", "k.19-argentina-from-1991-to-2002"),
        "K.20": ("Bolivia from 2014 to 2026", "k.20-bolivia-from-2014-to-2026-an-open-case"),
        "K.21": ("What do crises teach?", "k.21-what-do-crises-teach"),
    },
    "sources": [
        "**Questions 1 to 12.** The models of Appendix K with the numbers of Islandia, an imaginary country.",
        "**Question 13.** World Bank, World Development Indicators: reserves of Bolivia without gold.",
        "**Question 14.** World Bank, the [Global Macro Database](https://www.globalmacrodata.com/), and for East Asia "
        "Corsetti, Pesenti, and Roubini (1998), Table 36.",
    ],
}

QUESTIONS = [
    # ------------------------------------------------------------------ first class
    {
        "title": "The currency loses 10 percent",
        "text": "The dollar of Islandia loses 10 percent of its value, and the interest rate stays the same.",
        "predict": "Does output rise or fall? In which direction does the curve move?",
        "do": "Move the slider **e** from 0 to −10, and then to 10.",
        "look": "Who buys more, and who buys less, when home money becomes cheaper?",
        "more": "Which fall in demand, **a**, hurts output as much as **e** = 10?",
        "code": 'pm.is_lm().plot("goods market")',
        "minutes": 3,
        "note": "The arithmetic for the board: 10 times one third is 3.33, and 3.33 divided by 1.25 is 2.7.",
    },
    {
        "title": "Demand rises at home",
        "text": "The government cuts taxes, and demand rises by 4 percent of output. The exchange rate does not move.",
        "predict": "Does output rise more when the central bank fixes the quantity of money, or when it fixes its interest rate?",
        "do": "Run both cells, and move **a** to 4 in each graph.",
        "look": "What eats a part of the boom in the first graph, and not in the second?",
        "more": "Keep **a** at 4 in the first graph. How much money, **m**, brings the interest rate back to zero?",
        "code": ['pm.is_lm(bank="fixed money").plot()', 'pm.is_lm(bank="fixed rate").plot()'],
        "minutes": 4,
        "note": "Students know one answer already: with a fixed interest rate it is 3.2 percent. "
                "Ask whether fixed money gives more or less.",
    },
    {
        "title": "How wide is the canal between two lakes?",
        "text": "Output rises by 4 percent, so Islandia imports more. A higher interest rate must attract the foreign money that pays for it.",
        "predict": "Lenders react little (a mobility of 0.5), or they react a lot (5). In which case must the interest rate rise more?",
        "do": "Move the slider **b_k** from 0.5 to 5, and then to 10.",
        "look": "What happens to the line, and what does it mean for a country that lenders trust?",
        "more": "Lenders ask for a premium: move **f** to 2. What does the country pay now?",
        "code": 'pm.mundell_fleming("fixed", b_k=0.5).plot("external balance")',
        "minutes": 4,
        "note": "The picture: money is water, and interest rates are the levels of two lakes. If a wide canal joins them, "
                "the levels must be equal. If a dam stands between them, each lake keeps its own level. "
                "Capital mobility is the width of the canal.",
    },
    {
        "title": "Two policies on a fixed rate",
        "text": "Islandia has a fixed exchange rate, and money crosses the border freely.",
        "predict": "Which policy raises output: a tax cut, more money, both, or none?",
        "do": "Move the slider **a** to 4. Then look for a slider for the quantity of money.",
        "look": "Which curve follows the other? Why does the graph have no slider for money?",
        "more": "Demand falls: move **a** to −4. Which change of the exchange rate, **e**, brings output back to normal?",
        "code": 'pm.mundell_fleming("fixed").plot()',
        "minutes": 4,
        "note": "Remind students of the rule from Appendix J: on a peg, every dollar of new credit leaves as a dollar of reserves.",
    },
    {
        "title": "More money with a flexible rate",
        "text": "The central bank creates 4 percent more money, and the exchange rate is free.",
        "predict": "Output rises by 4 percent, and only the currency can bring the demand for it. How much must it lose: 4, 10, or 15 percent?",
        "do": "Move the slider **m** to 4. Then bring it back to 0, and move **a** to 4.",
        "look": "Which policy moves output now? Who pays for the tax cut?",
        "more": "Keep **a** at 4, and find the **m** that keeps the exchange rate where it was.",
        "code": 'pm.mundell_fleming("flexible").plot()',
        "minutes": 4,
        "note": "A hint for the arithmetic: demand must rise by 4 times 1.25 = 5 percent of output, "
                "and each percent of depreciation gives one third.",
    },
    {
        "title": "Which regime protects output?",
        "text": "Four shocks hit Islandia: less demand, a higher interest rate abroad, a lending boom, and a higher demand for money.",
        "predict": "For which shock is a fixed exchange rate better than a fixed quantity of money?",
        "do": "Run the cell, and compare the three rules for each shock.",
        "look": "Why does the third rule have no bars? What must the central bank know to follow it?",
        "more": "Move **i_w**, the interest rate abroad, to 3. Which rule turns this bad news into good news? Do you believe it?",
        "code": 'pm.mundell_fleming().plot("rules")',
        "minutes": 4,
        "note": "The figure compares a fixed rate, a flexible rate with fixed money, and a flexible rate with a bank that moves "
                "its interest rate to protect output. In the lending boom, the risk premium falls by 2 points.",
    },
    {
        "title": "The day after the announcement",
        "text": "The central bank announces 4 percent more money. Prices need three years to follow. In the end, the currency has lost 4 percent.",
        "predict": "What happens on the first day: a fall of 4 percent, a smaller one, or a larger one?",
        "do": "Run the cell. Then move the slider **n**, the years that prices need, to 1 and to 5.",
        "look": "Why does the currency move more when the prices in the shops move less?",
        "more": "With which **n** is the first fall exactly 4 percent?",
        "code": "pm.overshooting().plot()",
        "minutes": 4,
        "note": "Ask for a sketch before anybody runs the cell. Two students can draw theirs on the board.",
    },
    {
        "title": "Advice for one country",
        "text": "A president asks you: fixed or flexible? Choose a real country, and the shock that it fears most.",
        "predict": "Which shock is it, and which regime do you expect to protect output better?",
        "do": "Move the slider of your shock in both graphs: **a**, **i_w**, **f**, or **u**. Set the others to zero.",
        "look": "Keep one graph. Write the advice in one sentence, and the condition under which it is wrong.",
        "open": True,
        "code": ['pm.mundell_fleming("fixed").plot()', 'pm.mundell_fleming("flexible").plot()'],
        "minutes": 4,
        "note": "Start it in class and let students finish at home. At the beginning of the second class, three students "
                "present, two minutes each. Ask the others for the condition under which the advice is wrong.",
    },
    # ------------------------------------------------------------------ second class
    {
        "title": "The date of the attack",
        "text": "Islandia has money of 100, credit of 40, and credit that grows by 15 percent a year. Its reserves would last 6.1 years.",
        "predict": "Everybody can see this. Does the end come in year 6.1, earlier, or later? How much leaves on the last day?",
        "do": "Run the cell. Then move the slider **g_DC** to 0.10 and to 0.25.",
        "look": "Which line jumps on the day of the attack, and which one does not? Why?",
        "more": "A loan lowers credit, **DC**, from 40 to 30. How much time does it buy?",
        "code": "pm.speculative_attack().plot()",
        "minutes": 4,
        "note": "Give students the value ψ = 2. The rule on the slides before gives the date.",
    },
    {
        "title": "The same economy, with trust and with fear",
        "text": "Demand is 3 percent below normal. The government gives up its fixed rate if output falls by more than 5 percent.",
        "predict": "Does the fixed rate survive if people trust it? And if they fear a loss of 5 percent?",
        "do": "Run the cell. Then move **δ**, the loss that people fear, to 0 and to 8.",
        "look": "When does the same economy have two possible futures?",
        "more": "Move **a** to −7. Can trust still save the fixed rate?",
        "code": "pm.defend_or_quit().plot()",
        "minutes": 4,
        "note": "For the board: with trust, −3/1.25 = −2.4. With fear, (−3 − 5)/1.25 = −6.4.",
    },
    {
        "title": "Three percent of output stops arriving",
        "text": "Foreigners lent Islandia 3 percent of its output each year. One morning they stop.",
        "predict": "Which regime has the deeper recession, fixed or flexible? How deep: 3, 6, or 12 percent?",
        "do": "Run the cell. Then move **b_y**, the reaction of imports to output, to 0.5.",
        "look": "Which two ways does a country have to live without the loans? Which one is closed on a fixed rate?",
        "more": "A few lenders stay: move **b_k** to 1. How deep is the recession now?",
        "code": "pm.sudden_stop(s=3).plot()",
        "minutes": 4,
        "note": "3 divided by 0.25 is 12. Ask students whether they believe the number. The discussion comes after the figure.",
    },
    {
        "title": "A small shock in a country with large debts",
        "text": "A shock takes 2 percent from the currency. Firms owe foreign money equal to 60 percent of GDP.",
        "predict": "How far does the currency fall in the end? Is there one answer, or are there several?",
        "do": "Run the cell. Then move **d**, the debt, to 0.2, and bring it back to 0.6.",
        "look": "Where do the two lines meet? What must people believe to end at each point?",
        "more": "Keep **d** at 0.6 and raise **i**, the interest rate of the central bank. When does the crisis disappear?",
        "code": "pm.debt_in_foreign_money().plot()",
        "minutes": 4,
        "note": "Let students vote for one or for several. Then ask what would make a second answer possible.",
    },
    {
        "title": "Could you have forecast the end?",
        "text": "Bolivia fixed its exchange rate in 2011. You are in 2019, and you see its reserves without gold.",
        "predict": "In which year do the reserves reach zero, if they go on falling as they did from 2014 to 2019?",
        "do": "Run the first cell, the world of 2019. Then run the second one, what really happened.",
        "look": "What did the line get right? The fixed rate ended in June 2026. What did the line not see?",
        "more": "Write **\"with gold\"** in place of **\"without gold\"**. How much does the date move?",
        "code": ['pm.facts.international_reserves("Bolivia", start=2010, end=2019, trend=(2014, 2019), measure="without gold").plot()',
                 'pm.facts.international_reserves("Bolivia", start=2010, trend=(2014, 2019), measure="without gold").plot()'],
        "minutes": 4,
        "note": "Date this slide when you use it. The case describes the situation on December 30, 2026, and it is still moving. "
                "For the board: 13.5 divided by 1.7 is 7.9 years after the end of 2014.",
    },
    {
        "title": "Which crisis was it?",
        "text": "Four things can break: the reserves, the will of the government, the lending, or the balance sheets of firms and banks.",
        "predict": "Choose a country and a year that the slides did not discuss, such as Turkey in 2018, Ghana in 2022, or Sweden in 1992. What do you expect?",
        "do": "Write the country and the year in the cell, and run it.",
        "look": "Keep the graph. Write which part broke, the number that shows it, and what you do not know yet.",
        "open": True,
        "code": 'pm.facts.currency_crises("Turkey", year=2018).plot()',
        "minutes": 5,
        "note": "Work in pairs. An example for Thailand: banks and firms had short-term debts in dollars above the reserves of the "
                "country. Lenders stopped renewing them in 1997, after the central bank had promised most of its reserves. "
                "The third crisis explains the stop, and the fourth one explains why output fell by 7.6 percent. "
                "In the next class, three or four pairs present, two minutes each.",
    },
]
