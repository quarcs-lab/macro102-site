# The questions of the class on Chapter 14. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch14-financial-crises-and-the-short-run-model.html"

DECK = {
    "label": "Chapter 14",
    "title": "Financial crises and the short-run model",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch14/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book, and Harbor Boatworks is one of its firms. "
             "The Fed is the central bank of the United States. Output means short-run output: "
             "the distance between GDP and potential GDP, in percent.",
    "sections": {
        "14.1.1": ("The IS/MP model with a financial friction", "the-ismp-model-with-a-financial-friction"),
        "14.1.2": ("The new AD curve", "the-new-ad-curve-a-financial-friction-in-the-asad-model"),
        "14.1.3": ("Deflation and the zero lower bound", "deflation-and-the-zero-lower-bound"),
        "14.1.4": ("Asset prices and the policy responses", "balance-sheets-leverage-and-the-policy-responses"),
        "spread": ("The spread between corporate bonds and Treasuries", "fig.-1-the-spread-between-corporate-bonds-and-10-year-treasuries"),
        "numbers": ("Key numbers: the spread", "key-numbers-the-spread"),
        "housing": ("A housing bubble and a financial crisis", "fig.-2-a-housing-bubble-and-a-financial-crisis"),
        "zero": ("Key numbers: the zero lower bound", "key-numbers-the-zero-lower-bound"),
        "asad": ("The financial crisis in the AS/AD framework", "fig.-3-the-financial-crisis-in-the-asad-framework"),
        "rule": ("The fed funds rate and the Taylor rule", "fig.-4-the-fed-funds-rate-and-the-taylor-rule"),
        "potential": ("What happened to potential GDP?", "fig.-5-what-happened-to-potential-gdp"),
        "gap": ("Two estimates of the output gap", "key-numbers-two-estimates-of-the-output-gap"),
        "money": ("The growth of money", "fig.-6-the-growth-rate-of-various-money-supply-measures"),
        "shares": ("The price-earnings ratio in the stock market", "fig.-7-the-price-earnings-ratio-in-the-stock-market"),
        "assets": ("Financial assets of the Federal Reserve", "fig.-9-financial-assets-of-the-federal-reserve"),
        "expected": ("The fed funds rate: actual and expected", "fig.-10-the-fed-funds-rate-actual-and-expected"),
        "tfp": ("Total factor productivity in the United States", "fig.-11-u.s.-total-factor-productivity"),
        "14.8": ("The Great Depression in the short-run model", "the-great-depression-in-the-short-run-model"),
        "14.9": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Question 1.** U.S. Department of the Treasury (bonds of companies with a rating of A or better) and the Federal Reserve Board (government bonds of ten years), through FRED.",
        "**Questions 2, 3, 4, and 5.** The models of the book with the numbers of Islandia, an imaginary country.",
        "**Question 6.** OECD, Economic Outlook; World Bank, World Development Indicators; for the United States before 1960, the U.S. Bureau of Economic Analysis, through FRED, and a rough estimate of short-run output from the book.",
        "**Question 7.** Federal Reserve Board, through FRED. The forecasts are calculated from the interest rates of government bonds.",
        "**Question 8.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015) for GDP; World Bank for inflation and bank loans. The library says where each number comes from: `pm.facts.inflation(\"Spain\").sources()`.",
    ],
}

QUESTIONS = [
    {
        "title": "Fear in the spring of 2020",
        "text": "In October 2008, U.S. companies paid 4.8 points more interest than the government. "
                "In the spring of 2020, output fell even more than in 2009.",
        "predict": "How high was this premium in 2020: about 1, 2, or 6 points? "
                   "For how many months was it above 1.5?",
        "do": "Run the cell. Point at the highest month of 2020, and count the months above 1.5.",
        "look": "Why were lenders less afraid in 2020?",
        "more": "Write **\"2007-01\"** and **\"2010-12\"** in the place of the two months. How many months in a row was it above 1.5 then?",
        "code": 'pm.facts.interest_rate_spreads(start="2019-01", end="2021-12").plot()',
        "section": "spread",
        "minutes": 4,
        "note": "The text above the graph names the highest number, so students write their prediction before they run the cell. "
                "Output: in Chapter 9, the lowest quarter was 8.8 percent below potential in 2020, and 5.0 percent in 2009.",
    },
    {
        "title": "Investors ask for more",
        "text": "The profits of Harbor Boatworks grow by 2 percent a year. Investors ask for a return of 5 percent. "
                "Then they become afraid, and they ask for 7 percent.",
        "predict": "Does the price of a share fall by about 2, 20, or 40 percent?",
        "do": "Move the slider **R** from 0.05 to 0.07. Compare the two ratios.",
        "look": "The profits did not change. Why does the price react so strongly?",
        "more": "Move **R** to 0.10, and then to 0.12. Two points more again: is the fall larger or smaller, and why?",
        "code": 'pm.stock_price(R=0.05, g=0.02, payout=1).plot("price earnings")',
        "section": "14.1.4",
        "minutes": 3,
        "note": "The profits are the same, so the price falls by the same percentage as the ratio. "
                "In the cell, payout=1 means that the firm pays all its profits to the owners, as in the formula of the chapter.",
    },
    {
        "title": "The banks of Islandia become afraid",
        "text": "Demand in Islandia fell by 2 percent. The central bank cut its real rate from 2 to 0 percent, "
                "and output came back to potential. Now lenders ask for a premium of 3 points.",
        "predict": "Where does output go: to 0, −1, or −3 percent?",
        "do": "Move the slider **f** from 0 to 3.",
        "look": "Which rate do firms pay now? What is left of the cut?",
        "more": "Move **i**, the nominal rate of the central bank, from 2 to 0. How much of the recession is left?",
        "code": "pm.is_mp(i=2, pi=2, a=-2, f=0, b=1, r_bar=2).plot()",
        "section": "14.1.1",
        "minutes": 4,
        "note": "The graph starts after the cut: the nominal rate is 2 percent and inflation is 2 percent, so the real rate is 0. "
                "Hint for a quiet room: compare the rate that firms pay with 2 percent, the rate that keeps output at potential when demand is normal.",
    },
    {
        "title": "A premium that lasts",
        "text": "Another crisis: demand is normal, and inflation is 2 percent. A premium of 3 points begins, and it lasts twelve years. "
                "The central bank cuts when inflation falls.",
        "predict": "After ten years, what is still low: output, inflation, or both?",
        "do": "Move the slider **f** from 0 to 3. Point at year 1 and at year 10.",
        "look": "The premium is still there in year 10. What brings output back?",
        "more": "Write **\"interest rate\"** in the place of **\"path\"**, and move **f** again. Can a central bank do this in year 10?",
        "code": 'pm.as_ad(b=1, m=1, nu=0.5, years=12, f=0).plot("path")',
        "section": "14.1.2",
        "minutes": 4,
        "note": "Look only at the first ten years. After year 12 the premium ends, and the graph shows a boom. "
                "The sentence about oil above the graph belongs to Chapter 13: tell students to go past it.",
    },
    {
        "title": "Prices begin to fall",
        "text": "The premium is 3 points, and demand is weak again. The central bank has cut its nominal rate to zero, "
                "and output is 1 percent below potential. Then inflation falls from 2 to −1 percent.",
        "predict": "Everything becomes cheaper. Does output rise to 0, stay at −1, or fall to −4 percent?",
        "do": "Move the slider **pi** from 2 to −1.",
        "look": "The nominal rate and the premium are the same. Why do firms pay a higher real rate?",
        "more": "The government makes the banks safe: move **f** to 0. Is output back at potential?",
        "code": "pm.is_mp(i=0, pi=2, a=-2, f=3, b=1, r_bar=2).plot()",
        "section": "14.1.3",
        "minutes": 3,
        "note": "This is the economy of question 3 after the cut to zero. "
                "Hint: a firm repays its loan next year with money that buys more than today.",
    },
    {
        "title": "Did the spiral come to Japan?",
        "text": "In 1998, the interest rate in Japan was below 1 percent, and output was 2 percent below potential. "
                "With a rate that is stuck, the model sees a spiral.",
        "predict": "How low did inflation really go until 2003: to about −21, −5, or −1 percent?",
        "do": "Run the cell, and compare the model with the data. Then move **nu** from 0.5 to 0.1.",
        "look": "What was different in Japan: the slump, or how prices reacted to it?",
        "more": "Write **\"United States\"**, **1931**, **1933**, and **a=1.2** in the cell. What happened to output there?",
        "code": 'pm.deflationary_spiral(country="Japan", start=1998, end=2003, a=-5.2).plot("data")',
        "section": "14.1.3",
        "minutes": 4,
        "note": "The value a=-5.2 lets the model start at the output of Japan in 1998. nu is the slope of the Phillips curve: "
                "how much inflation falls when output is one percent below potential.",
    },
    {
        "title": "What did the bond market expect?",
        "text": "From the end of 2008, the rate of the Fed was close to zero. In June 2010, the bond market had a forecast for December 2012.",
        "predict": "Which rate did it expect: about 0, 0.5, or 2 percent?",
        "do": "Run the cell. Compare the dashed lines of 2010 and 2012 with what happened.",
        "look": "In January 2012, the Fed promised low rates until late 2014. How does this help a firm that needs a long loan?",
        "more": "Write 2021 in the place of 2012. Was the mistake in the same direction?",
        "code": "pm.facts.policy_interest_rate_forecasts(dates=[2010, 2012]).plot()",
        "section": "expected",
        "minutes": 3,
        "note": "Students know today that the rate stayed at zero. Ask them to think like a trader in June 2010.",
    },
    {
        "title": "Two minutes about one country in the crisis of 2008",
        "text": "Tell the story of one country between 2005 and 2015, with one graph and one number.",
        "predict": "Take one country, and write what you expect: did its output fall in 2009, and did prices fall too?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, the part of the model that fits, and what you do not know yet.",
        "open": True,
        "code": ['country = "Spain"\npm.facts.real_output(country, start=2005, end=2015, form="growth").plot()',
                 "pm.facts.inflation(country, start=2005, end=2015).plot()",
                 "pm.facts.bank_lending(country, start=2005, end=2015).plot()"],
        "section": "14.9",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The three graphs exist for most countries, rich and poor. A country without a crisis in 2009 is a good story too: "
                "ask why it was safe. Bank loans in percent of GDP can rise only because GDP falls.",
    },
]
