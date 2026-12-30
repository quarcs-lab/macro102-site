# The questions of the class on Chapter 15. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch15-dsge-models-the-frontier-of-business-cycle-research.html"

DECK = {
    "label": "Chapter 15",
    "title": "DSGE models",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch15/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book. In normal times its employment and its output are 1, "
             "so 0.95 means 5 percent less than usual. The real wage is what one hour of work can buy.",
    # sections with a number in the book have it as key; the figures have no numbers, so their keys are words
    "sections": {
        "15.1.1": ("The building blocks of a DSGE model", "the-building-blocks-of-a-dsge-model"),
        "15.1.2": ("Real business cycles", "real-business-cycles-the-solow-model-with-tfp-shocks"),
        "15.1.3": ("The labor market of a DSGE model", "the-labor-market-of-a-dsge-model"),
        "15.1.4": ("Sticky wages and sticky prices", "new-keynesian-additions-sticky-wages-and-sticky-prices"),
        "tfp": ("Productivity growth in the United States", "fig.-1-u.s.-total-factor-productivity-growth"),
        "adjusted": ("Two measures of productivity", "which-tfp-the-raw-solow-residual-and-the-utilization-adjusted-series"),
        "world": ("Productivity growth in 120 countries", "beyond-the-united-states-tfp-growth-in-120-countries"),
        "recessions": ("Productivity in recessions", "key-numbers-tfp-in-recessions"),
        "market": ("The labor market in the DSGE model", "fig.-2-the-labor-market-in-the-dsge-model"),
        "shock": ("A fall in productivity", "fig.-3-a-negative-tfp-shock-in-the-dsge-model"),
        "tax": ("A sales tax", "fig.-4-the-imposition-of-a-sales-tax-in-the-dsge-model"),
        "purchases": ("A rise in government purchases", "fig.-5-a-rise-in-government-purchases"),
        "stuck": ("Sticky wages", "fig.-6-sticky-wages-in-the-dsge-model"),
        "money": ("A monetary expansion with sticky wages", "fig.-7-a-monetary-expansion-with-sticky-wages"),
        "prices": ("A monetary expansion with sticky prices", "fig.-8-a-monetary-expansion-with-sticky-prices"),
        "estimated": ("Shocks in an estimated model",
                      "textbook-figs.-15.9-15.10-and-15.13-monetary-and-financial-shocks-in-the-smetswouters-model"),
        "news": ("Good news with flexible prices", "fig.-9-good-news-in-the-dsge-model-flexible-prices"),
        "flip": ("Good news with sticky prices", "fig.-10-good-news-in-the-dsge-model-sticky-prices"),
        "15.8": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Question 1.** John Fernald, Federal Reserve Bank of San Francisco: growth of total factor productivity in U.S. business, adjusted for the use of machines and workers.",
        "**Questions 2 and 8.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015).",
        "**Questions 3 to 7.** The model of Chapter 15 with the numbers of Islandia, an imaginary country.",
        "**Question 8, the first graph.** International Monetary Fund, World Economic Outlook Database, and Penn World Table 11.0.",
    ],
}

QUESTIONS = [
    {
        "title": "Four other recession years",
        "text": "The first slide was about 2009. The United States also had recessions in 1974, 2001, 2008, and 2020.",
        "predict": "In how many of these four years did productivity fall: in all four, in two, or in none?",
        "do": "Run the cell. Point at each of the four years.",
        "look": "If bad productivity caused every recession, what would this graph look like?",
        "more": "Find the year with the deepest fall. Was it a recession year?",
        "code": 'pm.facts.productivity(measure="adjusted growth").plot()',
        "section": "tfp",
        "minutes": 3,
        "note": "Gray areas are recessions. A point below zero means that productivity fell in that year. "
                "Ask for a show of hands for four, two, and none before anybody runs the cell.",
    },
    {
        "title": "Germany in 2009",
        "text": "In 2009, output in Germany fell by 5.5 percent. Growth of output has three sources: "
                "machines and buildings (capital), workers (labor), and productivity, the part that is left.",
        "predict": "Which of the three explains most of the fall in Germany?",
        "do": "Run the cell. Point at 2009, and read the three parts.",
        "look": "The factories and the knowledge of the workers were still there in 2009. "
                "So what can such a number for productivity mean?",
        "more": "Write **\"United States\"** in the place of Germany. What is different there in 2009?",
        "code": 'pm.facts.sources_of_growth("Germany", start=2005, end=2012).plot()',
        "section": "world",
        "minutes": 4,
        "note": "The graph counts workers, not hours. Do not explain the number before students have tried: "
                "the last step is the main idea of the act.",
    },
    {
        "title": "A bad year for productivity",
        "text": "In Islandia, employment and output are 1. After a bad season, productivity is 10 percent lower for a while. Consumption does not change.",
        "predict": "Does output fall by less than 10 percent, by 10 percent, or by more?",
        "do": "Move the slider **A** from 1 to 0.90.",
        "look": "Which curve moved? What happened to employment and to the real wage, and why does it matter for output?",
        "more": "Move **A** to 1.10. Do people work more or less in a good year?",
        "code": "pm.dsge().plot()",
        "section": "shock",
        "minutes": 3,
        "note": "A is productivity. The blue line of the notebook is labor demand, as on the slide before. "
                "Many students say 10 percent, because output is proportional to A when employment is fixed.",
    },
    {
        "title": "A tax or a bad year?",
        "text": "Productivity in Islandia is normal again. Now the government takes 10 percent of the sales of every firm for one year.",
        "predict": "Compare with the last question. Is the fall of employment smaller, the same, or larger? And the fall of output?",
        "do": "Move the slider **tau** from 0 to 0.10. Leave **A** at 1.",
        "look": "What do a tax and a bad year have in common for a firm that hires? What is different for the country?",
        "more": "Which value of **A** brings employment back to 1 when **tau** stays at 0.10?",
        "code": "pm.dsge(tau=0).plot()",
        "section": "tax",
        "minutes": 4,
        "note": "Students need their numbers from question 3: write employment and output of the bad year on the board. "
                "The sentence above the graph asks about A, the experiment of question 3: here students move tau.",
    },
    {
        "title": "The government spends more",
        "text": "The government of Islandia buys more for many years, and future taxes will pay for it. "
                "Households expect the taxes, and cut consumption from 0.60 to 0.55.",
        "predict": "Which curve moves: labor demand or labor supply? Do people work more or less, and does the real wage rise or fall?",
        "do": "Move the slider **c** from 0.60 to 0.55.",
        "look": "Is this a boom that households like? Look at employment, the real wage, and consumption.",
        "more": "The opposite case: good news about the future raises consumption to 0.70. Do people work more today?",
        "code": "pm.dsge().plot()",
        "section": "purchases",
        "minutes": 3,
        "note": "Hint for a quiet room: government purchases are in neither curve. What did households change? "
                "The sentence above the graph speaks of A: here students move c.",
    },
    {
        "title": "Prices rise, and wages do not",
        "text": "In Islandia, the wage is stuck at 0.75 dollars, too high for full employment. The central bank lowers its interest rate, "
                "people spend more, and prices rise by 10 percent.",
        "predict": "The real wage falls by about 9 percent. Does employment rise by about 3, 10, or 30 percent?",
        "do": "Move the slider **P** from 1 to 1.10. Divide the new employment by the old one.",
        "look": "Who gains from the higher prices, and who pays for them?",
        "more": "Go on with **P**, step by step. At which price level is nobody unemployed?",
        "code": "pm.dsge(W_bar=0.75, P=1).plot()",
        "section": "money",
        "minutes": 4,
        "note": "The real wage is the wage divided by the price level: 0.75 divided by 1.10 is 0.68. "
                "The starting point is the picture of the slide before.",
    },
    {
        "title": "How long does a shock last?",
        "text": "Productivity in Islandia falls by 3 percent. In each quarter, 96 percent of the loss is still there in the next one. "
                "After 16 quarters, half of the loss is gone.",
        "predict": "Now only 80 percent is still there in the next quarter. Is half of the loss gone after 13, 8, or 3 quarters?",
        "do": "Move the slider **rho** from 0.958 to 0.80.",
        "look": "The number changed only a little. Why does the shock become so much shorter?",
        "more": "Move **rho** to 0.99. How many years does the first half take now?",
        "code": 'pm.dsge(A=0.97).plot("impulse response")',
        "section": "15.1.1",
        "minutes": 3,
        "note": "The share that is left after one quarter is called rho. The slider starts at 0.958, which the text rounds to 96 percent.",
    },
    {
        "title": "Two minutes about one recession",
        "text": "Tell the story of one recession in a country that you choose, with one graph and one number.",
        "predict": "Take one country, and write what you expect: in which year since 1990 did output fall most, and why?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "In your year, which part fell most: capital, labor, or productivity? Is this a cause, or do machines stand still? "
                "Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Mexico"\npm.business_cycle(country).plot("growth")',
                 "pm.facts.sources_of_growth(country, start=1990).plot()",
                 'pm.dsge(country=country).plot("data")'],
        "section": "15.8",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "Mexico is an example: its output fell in 1995, in 2009, and in 2020. Ask each student for one reason that is not a loss of knowledge. "
                "The last cell stops with a message for a few countries, such as Vietnam or Haiti, because the data have no productivity there: the first two graphs are enough.",
    },
]
