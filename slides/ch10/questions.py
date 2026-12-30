# The questions of the class on Chapter 10. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch10-the-great-recession-and-the-covid-19-pandemic-a-first-look.html"

DECK = {
    "label": "Chapter 10",
    "title": "The Great Recession and the Covid-19 pandemic: a first look",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch10/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Most questions use real data. Questions 3 and 4 use banks of Islandia, the imaginary country of the book. "
             "Own money is what a bank owns minus what it owes. It belongs to the owners of the bank.",
    "sections": {
        "10.1.1": ("Measuring booms, busts and recoveries", "measuring-booms-busts-and-recoveries"),
        "10.1.2": ("Balance sheets and leverage", "balance-sheets-and-leverage"),
        "10.1.3": ("Bank runs and liquidity crises", "bank-runs-and-liquidity-crises"),
        "10.1.4": ("Interest rate spreads: a thermometer of fear", "interest-rate-spreads-a-thermometer-of-fear"),
        "10.1.5": ("Short-run output and the cost of a slump", "short-run-output-and-the-cost-of-a-slump"),
        "10.1.6": ("The components of GDP in a recession", "the-components-of-gdp-in-a-recession"),
        "10.1.7": ("Lives lost and their value", "lives-lost-and-their-value"),
        "houses": ("House prices in the United States", "fig.-1-a-bursting-bubble-in-u.s.-housing-prices"),
        "world": ("House prices in other countries", "beyond-the-u.s.-house-prices-in-other-countries"),
        "fed": ("The Fed funds rate", "fig.-2-the-fed-funds-rate"),
        "spread": ("Interest rate spreads between banks", "fig.-3-liquidity-and-risk-shocks-from-interest-rate-spreads"),
        "shares": ("Real stock prices", "fig.-4-the-sp-500-stock-price-index-real"),
        "deaths": ("Deaths and lost output in the pandemic", "fig.-5-international-covid-19-deaths-and-lost-gdp"),
        "gdp": ("GDP in the pandemic", "fig.-6-gdp-in-select-oecd-countries"),
        "jobs": ("Jobs in the United States", "fig.-7-nonfarm-employment-in-the-u.s.-economy"),
        "workers": ("Employment in other countries", "beyond-the-u.s.-employment-in-other-countries"),
        "gap": ("Short-run output in the United States", "fig.-8-u.s.-short-run-output-ỹ"),
        "unemployment": ("The unemployment rate", "fig.-9-the-u.s.-unemployment-rate"),
        "table": ("Two recessions and the average one", "table-10.1-changes-in-key-macroeconomic-variables-in-recessions"),
        "crises": ("A comparison with other financial crises", "table-10.2-a-comparison-to-other-financial-crises"),
        "inflation": ("Inflation after the pandemic", "key-numbers-when-inflation-returned"),
        "core": ("Core inflation", "key-numbers-food-and-energy"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 1 and 8.** Bank for International Settlements, real prices of houses.",
        "**Question 2.** Federal Reserve Bank of St. Louis, TED spread; Federal Reserve Board, commercial paper, through FRED.",
        "**Questions 3 and 4.** Two calculations with the balance sheets of Chapter 10. The banks are imaginary.",
        "**Question 5.** Our World in Data, from the World Health Organization; OECD, Quarterly National Accounts.",
        "**Questions 6 and 8.** U.S. Bureau of Labor Statistics and OECD, unemployment rates, through FRED.",
        "**Question 7.** U.S. Bureau of Labor Statistics, through FRED; Eurostat; OECD Data Explorer; International Monetary Fund, Consumer Price Index.",
        "**Question 8.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015) for real GDP.",
    ],
}

QUESTIONS = [
    {
        "title": "House prices in three countries of Europe",
        "text": "After 2005, real house prices in the United States fell by 36 percent. What happened in Germany, Ireland, and Spain?",
        "predict": "For each one, choose: a larger fall, a smaller one, or almost no fall.",
        "do": "Run the cell. Every line starts at 100. Find its lowest point.",
        "look": "Take the largest fall. If prices then rise by the same percentage, are they back at 100? Calculate.",
        "more": "Write 1997 and 2007 in the place of the two years. Which countries had a boom before the fall?",
        "code": 'pm.facts.house_prices(["Germany", "Ireland", "Spain"],\n                      start=2007, end=2015, form="index").plot()',
        "section": "world",
        "minutes": 4,
        "note": "Real means after inflation. The text above the graph gives the first and the last number, and not the lowest one. "
                "Students read it with the pointer on the line. For the last step they need one division, 100 by the lowest number.",
    },
    {
        "title": "When did banks become afraid of each other?",
        "text": "Banks lend to one another. The extra interest over a safe loan to the government is the spread. "
                "The bank Lehman Brothers failed in September 2008.",
        "predict": "When did it first rise above 1 point: a year before, in that month, or later?",
        "do": "Run the cell. On the line of loans between banks, find the first month above 1 point, and the highest.",
        "look": "Why do banks ask each other for more interest?",
        "more": "Write 2019 and 2021 in the place of the two years. How high was it in the pandemic?",
        "code": 'pm.facts.interest_rate_spreads(measure="banks", start=2006, end=2009).plot()',
        "section": "spread",
        "minutes": 3,
        "note": "The graph has two lines. Use the one of loans between banks (LIBOR). The other line is a loan that a bank takes by selling a paper, "
                "and it tells the same story.",
    },
    {
        "title": "The same loss for two banks",
        "text": "Two banks have assets of 100. Careful Bank has own money of 20 and debt of 80. "
                "Bold Bank has own money of 4 and debt of 96. The assets lose 3 percent.",
        "predict": "How much of their own money do the owners of each bank lose: 3, 15, or 75 percent?",
        "do": "Run the cell. Then change **fall** from 3 to 5, and run it again.",
        "look": "Both lost the same amount. Why is one in danger? Who loses when own money is below zero?",
        "more": "How large a fall can Careful Bank survive?",
        "code": 'fall = 3   # change only this number: the assets lose 3 percent\n\n'
                'own_money = {"Careful Bank": 20, "Bold Bank": 4}\n'
                'pm.table({bank: {"debt": 100 - own, "own money before": own, "own money after": own - fall,\n'
                '                 "change of own money, percent": -100 * fall / own} for bank, own in own_money.items()},\n'
                '         title=f"Two banks with assets of 100 that lose {fall} percent")',
        "section": "10.1.2",
        "minutes": 4,
        "note": "Students change one number, the first one. The rest of the cell only draws the table. "
                "Ask for the prediction in percent of the own money, not of the assets.",
    },
    {
        "title": "Everybody wants the money back",
        "text": "A bank has deposits of 1,000, cash of 100, and net worth of 200. "
                "After a rumor, all depositors come on the same day. Assets sold in a hurry bring 10 percent less.",
        "predict": "Does the bank survive this day? And if the hurry costs 20 percent?",
        "do": "Run the cell, and read the last row. Then change **discount** from 10 to 20, and run it again.",
        "look": "Yesterday the bank owned more than it owed. What destroyed it? What would you do?",
        "more": "Keep 20, and write 300 for **cash**. Does the bank survive now?",
        "code": 'discount = 10   # change this number: a sale in a hurry brings 10 percent less\n'
                'cash = 100\n\n'
                'leave = [100, 400, 700, 1000]\n'
                'loss = [max(0, w - cash) * discount / (100 - discount) for w in leave]\n'
                'pm.table({"deposits that leave": leave, "loss from the hurry": loss, "net worth after": [200 - x for x in loss]},\n'
                '         title=f"A bank run, when a sale in a hurry brings {discount} percent less", decimals=0)',
        "section": "10.1.3",
        "minutes": 4,
        "note": "Net worth is the own money of the bank, 200 on the balance sheet. The bank needs 900 more than its cash, "
                "so it has to sell assets for 900. With a discount of 10 percent, it must give away assets of 1,000 to get 900.",
    },
    {
        "title": "Deaths and lost output",
        "text": "Countries paid for the pandemic with lives and output. "
                "Lost output is how far GDP was below its level of 2019, added up, in percent of the GDP of one year.",
        "predict": "Deaths to the right, lost output up: do the points go up, go down, or show no pattern?",
        "do": "Run the cell. Then write **\"United Kingdom\"** in the place of the United States, and compare the two.",
        "look": "What did the two share, and what not? What could be the reason?",
        "more": "Find a country with few deaths and much lost output.",
        "code": 'pm.facts.pandemic_deaths_and_lost_output(country="United States").plot()',
        "section": "deaths",
        "minutes": 3,
        "note": "The sentence above the graph names the marked country with both numbers. It also gives the slope of the line, "
                "so collect the predictions before students run the cell.",
    },
    {
        "title": "The way back to 5 percent",
        "text": "Unemployment in the United States was 4.4 percent in May 2007 and 3.5 percent in February 2020. "
                "Then came two recessions.",
        "predict": "After its highest month, how long was the way back to 5 percent? "
                   "For each recession: about 1, 3, or 6 years.",
        "do": "Run the cell. For each one, find the highest month, and the first with 5 percent or less.",
        "look": "Compare the height of the peaks with the way back. What was different for banks?",
        "more": "Write **[\"United States\", \"Spain\"]** in the place of the country. Was Spain back by 2022?",
        "code": 'pm.facts.unemployment_rate("United States", start=2005, end=2022).plot()',
        "section": "unemployment",
        "minutes": 4,
        "note": "The text above the graph names the peak of 2020, but not the time of the way back. "
                "Students do not need the exact month: half a year more or less is fine.",
    },
    {
        "title": "Inflation without energy and food",
        "text": "In 2022, inflation reached 10.6 percent in the euro area, 9.6 in the United Kingdom, and 9.1 in the United States. "
                "Core inflation leaves out energy and food.",
        "predict": "Put the three in order for core inflation in 2022. Is it the same order?",
        "do": "Run the cell. Then write **\"core\"** in the place of \"consumer prices\", and read the highest points in 2022.",
        "look": "What does the new order say about the reasons for inflation?",
        "more": "Which of the three had the highest core inflation in 2023?",
        "code": 'pm.facts.inflation(["United States", "Euro area", "United Kingdom"],\n'
                '                   start="2020-01", measure="consumer prices").plot()',
        "section": "core",
        "minutes": 3,
        "note": "The graph shows the usual percent change over twelve months. The figure on core inflation in the deck and in the chapter uses changes in logs, "
                "which are up to half a point lower at the peaks.",
    },
    {
        "title": "Two minutes about two recessions",
        "text": "Which recession was worse for one country: the one after 2007, or the one of 2020?",
        "predict": "Take one country, and write what you expect for its output, its unemployment, and its house prices.",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Compare depth and length. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Iceland"\npm.facts.real_output(country, start=2005, form="growth").plot()',
                 "pm.facts.unemployment_rate(country, start=2005).plot()",
                 "pm.facts.house_prices(country, start=2005).plot()"],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "House prices exist for 58 countries. For a country without them, such as Bolivia, the last cell says so, and students use the first two. "
                "The United States is not a good choice, because the class has just seen it.",
    },
]
