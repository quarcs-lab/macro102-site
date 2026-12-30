# The questions of the class on Chapter 4. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch04-a-model-of-production.html"

DECK = {
    "label": "Chapter 4",
    "title": "A model of production",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch04/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book, and Mainland is its rich neighbor. "
             "Harbor Boatworks is the company that rents all machines and hires all workers of Islandia. "
             "Real countries are compared with the United States: 0.25 means one quarter of the American number.",
    # the sections of a chapter have no numbers, so the keys are words
    "sections": {
        "big": ("Model overview", "model-overview"),
        "model": ("The production model", "the-production-model"),
        "machines": ("The diminishing marginal product of capital", "fig.-1-the-diminishing-marginal-product-of-capital"),
        "solve": ("Solving the model", "solving-the-model"),
        "markets": ("Supply and demand for capital and labor", "fig.-2-supply-and-demand-for-capital-and-labor"),
        "shares": ("The factor shares add up to output", "key-numbers-the-factor-shares-add-up-to-output"),
        "stocks": ("Capital income and the stock market", "capital-income-and-the-stock-market"),
        "predicts": ("What the model predicts", "what-the-model-predicts"),
        "accounting": ("Development accounting", "development-accounting-capital-and-tfp-across-countries"),
        "capital": ("Predicted income of eight countries", "fig.-4-predicted-per-capita-gdp-in-the-production-model"),
        "test": ("Prediction and data in 110 countries", "fig.-5-the-models-prediction-for-per-capita-gdp"),
        "tfp": ("Total factor productivity", "total-factor-productivity"),
        "two": ("Two production functions", "fig.-6-the-u.s.-and-chinese-production-functions"),
        "world": ("TFP in 110 countries", "fig.-7-measuring-tfp-so-the-model-fits-exactly"),
        "gap": ("Capital or TFP?", "key-numbers-capital-or-tfp"),
        "return": ("What the accounting shows", "what-the-model-predicts-1"),
        "korea": ("Korea at night", "a-figure-we-cannot-draw-korea-at-night-textbook-fig.-4.8"),
        "reform": ("Reform and growth: China and Russia", "reform-and-growth-china-and-russia"),
        "end": ("Concluding remarks", "concluding-remarks"),
        "problems": ("Practice problems", "practice-problems"),
    },
    "sources": [
        "**Questions 1, 2, 3, and 7.** The production model of Chapter 4 with the numbers of Islandia, an imaginary country.",
        "**Questions 4, 5, 6, and 8.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015). "
        "Capital per person is an estimate of the book from the investment of each country, and productivity is computed from it.",
    ],
}

QUESTIONS = [
    {
        "title": "Twice the machines, the same crew",
        "text": "Harbor Boatworks has 64 workers and 8 machines, and makes 32 tons a year. It rents 8 more machines and hires nobody.",
        "predict": "How many tons does it make with 16 machines: 64, 48, or 40?",
        "do": "Move the slider **K** from 8 to 16.",
        "look": "What did the first eight machines make, and what did the next eight add? Every machine is equally good, so what is different?",
        "more": "Now move **L** to 128 too. How many tons, and why this number?",
        "code": "pm.production(K=8, L=64).plot()",
        "section": "machines",
        "minutes": 4,
        "note": "Many students say 64, because twice the machines sounds like twice the output. "
                "Send them back to the slide before: which inputs did we double there?",
    },
    {
        "title": "All of Islandia gets more machines",
        "text": "Islandia now has twice as many machines and the same number of workers. All are employed.",
        "predict": "What happens to the rental price of a machine, and to the wage: up, down, or no change?",
        "do": "Run both cells. In each graph, move the slider **K** from 1 to 2.",
        "look": "In one market supply moves, and in the other demand. Which one is which, and why?",
        "more": "Islandia gets older: put **K** back to 1, and move **L** to 0.75. Who gains?",
        "code": ['pm.production().plot("capital market")', 'pm.production().plot("labor market")'],
        "section": "markets",
        "minutes": 4,
        "note": "Most students know the direction of the rental price, and are divided about the wage. Some think that machines replace workers. "
                "Ask what one more machine does to the output of the person who works with it.",
    },
    {
        "title": "Who gets the larger part?",
        "text": "Workers earn wages, and the owners of machines earn rents. Together, this is all the income of Islandia.",
        "predict": "Which change raises the share of income that goes to workers: more machines, more workers, or better technology?",
        "do": "Move **K**, then **L**, and then **A**. Put each one back to 1 before you move the next. At the end, move **alpha** to 0.5.",
        "look": "Which slider changes the two shares? Use the formula of the wage to say why.",
        "more": "Suppose that workers get only 45 percent of GDP. Which **alpha** gives this result?",
        "code": 'pm.production().plot("shares")',
        "section": "shares",
        "minutes": 3,
        "note": "The last question showed that a new machine raises the wage. So most students expect that more machines raise the share of workers too. "
                "Let them say it before they test it.",
    },
    {
        "title": "India with the productivity of the United States",
        "text": "In 2023, India had 9 percent of the capital per person of the United States. "
                "Suppose that this is the only difference.",
        "predict": "How much of American income would India then have: 9, 25, or 45 percent?",
        "do": "The graph starts with the true productivity, 0.27. Move the slider **A** to 1, the American one.",
        "look": "Compare the gap in machines with the gap in income. Which one is larger, and why?",
        "more": "Leave **A** at 1, and move **K** to 0.25. Which rises more, capital or income?",
        "code": 'pm.production(country="India").plot("per person")',
        "section": "capital",
        "minutes": 4,
        "note": "Every number is compared with the United States, so 1 is the American value. "
                "Islandia had the same lesson with 8 and 16 machines: remind a quiet room of question 1. "
                "If somebody asks where the 0.27 comes from: Act III measures it.",
    },
    {
        "title": "India and 109 other countries",
        "text": "India has only 12 percent of American income. "
                "In the graph, a country on the dotted line has the income that the model predicts.",
        "predict": "Above the line, a country is poorer than predicted. How many of the 110 countries are there: 40, 70, or more than 100?",
        "do": "Run the cell. Look at the poorest countries, and then at the richest ones.",
        "look": "Where is the model almost right, and where not? What does it leave out?",
        "more": "Move the slider **alpha** to 1. Which countries does the model miss now?",
        "code": 'pm.production(country="India").plot("data")',
        "section": "test",
        "minutes": 4,
        "note": "The text above the graph gives the count, so collect the predictions first. Both axes are ratio scales. "
                "The United States is on the line, because every number is compared with it.",
    },
    {
        "title": "Japan catches up in machines",
        "text": "In 1990, Japan had 80 percent of the capital per person of the United States, and 78 percent of its income. "
                "By 2023 its capital was at 95 percent.",
        "predict": "Where was the income of Japan in 2023: at 95, 82, or 61 percent of the American one?",
        "do": "Run the cell for 2023. Then move the slider of the years back to 1990.",
        "look": "There are two curves, and two points for Japan. What does the distance between the two points show?",
        "more": "Write **\"China\"** in the place of Japan. What is different there?",
        "code": 'pm.production().plot("capital and income", country="Japan")',
        "section": "two",
        "minutes": 4,
        "note": "The numbers compare Japan with the United States. A lower number does not mean that Japan became poorer: "
                "its income per person rose from about 33,800 to 44,300 dollars, and the American one rose faster.",
    },
    {
        "title": "Where does a machine earn more?",
        "text": "Islandia has one eighth of the machines per worker of Mainland, where the rental price of a machine is 0.33.",
        "predict": "Islandia also has only one quarter of the productivity of Mainland. Does a machine earn more, less, or the same there?",
        "do": "The graph starts with equal productivity. Read the rental price. Then move the slider **A** from 1 to 0.25.",
        "look": "You own a machine. To which country do you send it, and why?",
        "more": "A reform lifts **A** to 0.5. Where do investors send their machines now?",
        "code": 'pm.production(K=0.125).plot("capital market")',
        "section": "return",
        "minutes": 4,
        "note": "Two forces work against each other: few machines raise the return, and low productivity lowers it. "
                "Ask which one wins before anybody moves the slider.",
    },
    {
        "title": "Two minutes about one country",
        "text": "Explain the income of one country, with one graph and one number. Is it about machines, or about productivity?",
        "predict": "Take a country that you know. Is it far from the United States because of its capital, or because of its productivity?",
        "do": "Write its name in the first line, and run the two cells. In the first graph, press **Play**.",
        "look": "Keep one graph. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Thailand"\npm.production().plot("capital and income", country=country)',
                 'pm.facts.income_per_person(country, start=1980, measure="Penn World Table", form="relative").plot()'],
        "section": "gap",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The first graph has the 110 countries with data since 1960. Vietnam, Poland, and Russia are not among them, and the cell then says so: choose a neighbor. "
                "The United States is the other country of every graph, so it does not work. Productivity is what the model leaves open, so a reason for it is an idea and not a result.",
    },
]
