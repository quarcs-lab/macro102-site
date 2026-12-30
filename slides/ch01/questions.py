# The questions of the class on Chapter 1. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch01-introduction-to-macroeconomics.html"

DECK = {
    "label": "Chapter 1",
    "title": "Introduction to macroeconomics",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch01/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Three questions use data of real countries. Three others use Islandia, the imaginary island country of the book, "
             "where people offer work and firms hire them. Mainland is its neighbor. In the last question you choose the country.",
    "sections": {
        "1.1.1": ("Measuring the facts: rates, ratios and the output gap", "measuring-the-facts-rates-ratios-and-the-output-gap"),
        "1.1.2": ("Growth rates and compound growth", "growth-rates-and-compound-growth"),
        "1.1.3": ("How a model works: the labor market", "how-a-model-works-the-labor-market"),
        "1.1.4": ("Extension: a minimum wage", "extension-a-minimum-wage"),
        "income": ("GDP per person in six countries", "fig.-1-gdp-per-person-in-six-countries"),
        "ratios": ("How much richer?", "key-numbers-how-much-richer"),
        "jobs": ("The employment-population ratio of the United States", "fig.-2-the-u.s.-employment-population-ratio"),
        "world": ("Employment around the world", "beyond-the-united-states-employment-around-the-world"),
        "inflation": ("Inflation in rich countries", "fig.-3-inflation-rates-in-certain-rich-countries"),
        "unemployment": ("Unemployment in the United States, Europe and Japan", "fig.-4-the-unemployment-rate-in-the-u.s.-europe-and-japan"),
        "1.6": ("What a model does", "what-a-model-does"),
        "1.7": ("The long run and the short run", "the-long-run-and-the-short-run"),
        "gap": ("The short run: the output gap", "the-short-run-the-output-gap"),
        "1.8": ("Solving a model: the labor market", "solving-a-model-the-labor-market"),
        "1.9": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 1 and 7.** Maddison Project Database 2023 (Bolt and van Zanden 2024), in dollars of 2022.",
        "**Questions 2 and 7.** International Labour Organization, modelled estimates, through the World Bank, World Development Indicators.",
        "**Questions 3 and 7.** World Bank, World Development Indicators; for the United States, U.S. Bureau of Labor Statistics, through FRED.",
        "**Questions 4, 5, and 6.** Models of the book with the numbers of Islandia, an imaginary country.",
    ],
}

QUESTIONS = [
    {
        "title": "The gap of 25 times, then and now",
        "text": "In 2022, income per person in the United States was 25 times the income per person in Ethiopia.",
        "predict": "Was the gap in the year 2000 smaller than in 2022, about the same, or larger?",
        "do": "Run the cell. Point at the line of Ethiopia in 1950, in 2000, and in 2022.",
        "look": "Income in the United States grew before 2000 and after 2000. So what must be different about Ethiopia in the two periods?",
        "more": "Write **\"South Korea\"** in the place of Ethiopia. How far did it get by 2022?",
        "code": 'pm.facts.income_per_person(["United States", "Ethiopia"], start=1950, form="relative").plot()',
        "section": "ratios",
        "minutes": 4,
        "note": "This is the first question of the course, so show the three steps once: write the prediction, run the cell, "
                "say why. The graph gives the United States the number 100. A country at 4 has 4 percent of its income, "
                "so the gap is 100 divided by 4, or 25 times.",
    },
    {
        "title": "One pandemic, three countries",
        "text": "In 2020, a pandemic kept customers at home. In the United States, the employment rate was 4 points lower than in 2019.",
        "predict": "And in Germany and Japan? Did the rate fall by about 4 points too, by 2 to 3, or by less than 2?",
        "do": "Run the cell. Compare 2019 with 2020 for each country.",
        "look": "Customers stayed at home in all three countries. What can a firm or a government do so that people keep their jobs?",
        "more": "Write **\"Spain\"** in the list too. To which country is it similar?",
        "code": 'pm.facts.employment_rate(["Germany", "Japan", "United States"], start=2017).plot()',
        "section": "world",
        "minutes": 4,
        "note": "The graph shows one number for each year. The monthly fall of the last slide, 9.9 points, lasted only a short time, "
                "so the average of the year fell by less. Say this before students start.",
    },
    {
        "title": "The country with the fastest prices",
        "text": "Germany, Japan, and the United States are rich countries. All three had years of high inflation after 1970.",
        "predict": "Which one had the highest inflation in a single year? Which one had the lowest inflation after 1990?",
        "do": "Run the cell. Find the highest point of each line. Then look at the years after 1990.",
        "look": "Some people say that a country has high inflation because of its culture. Does the graph agree?",
        "more": "Write **\"Argentina\"** in the list too. What happens to the other three lines, and why?",
        "code": 'pm.facts.inflation(["Germany", "Japan", "United States"], start=1970).plot()',
        "section": "inflation",
        "minutes": 4,
        "note": "Ask for a show of hands for each country before students run the cell. Inflation of 8 percent means that a basket "
                "for 100 dollars costs 108 dollars one year later.",
    },
    {
        "title": "Firms want more workers",
        "text": "In a village of Islandia, the wage is 10 dollars, and 20 people work. Then a large order arrives. "
                "At every wage, firms want 6 more workers.",
        "predict": "How many people work now: 20, 24, or 26? And the wage?",
        "do": "Move the slider **a_d**, the demand for workers, from 30 to 36.",
        "look": "Why does the wage move at all? What does it do to the plans of the people, and of the firms?",
        "more": "Go back to 30. Move **a_s** to 6: people ask for more pay. What rises, and what falls?",
        "code": 'pm.labor_market(a_d=30, a_s=0, b_s=0.5, name="the village").plot()',
        "section": "1.1.3",
        "minutes": 4,
        "note": "This is the first model with sliders. Employment is on the horizontal axis and the wage on the vertical one. "
                "A dashed line shows the market before the change. In the equations of the last slide, the village has "
                "a = 2, l = 0, and f = 30. The library writes demand and supply with the wage on the left side, so a_d is f.",
    },
    {
        "title": "A minimum wage in the village",
        "text": "Firms want as many workers as at the start, so the wage is again 10 dollars, and 20 people work. "
                "Then a new law says that nobody may pay less than 14 dollars.",
        "predict": "How many people look for a job and find none: 4, 8, or 12?",
        "do": "Move the slider **w_bar**, the lowest wage that the law allows, from 10 to 14.",
        "look": "Who are the people without a job? Did all of them work before the law?",
        "more": "Move **w_bar** to 8. What does the law change now, and why?",
        "code": 'pm.labor_market(a_d=30, a_s=0, b_s=0.5, w_bar=10, name="the village").plot()',
        "section": "1.1.4",
        "minutes": 4,
        "note": "The page calls w_bar the rigid wage: the wage cannot fall below it. The text above the graph asks about a_d. "
                "Tell students to leave a_d alone. The last line under the graph counts: N people want to work, L people work, "
                "and U is the difference.",
    },
    {
        "title": "One point more, for a hundred years",
        "text": "Islandia and its neighbor Mainland begin with the same income per person. It grows by 2 percent a year in Islandia, and by 3 percent in Mainland.",
        "predict": "After 100 years, is Mainland 1.1 times, 2 times, or 2.7 times as rich as Islandia?",
        "do": "Write down the income of year 100. Move the slider **g** from 0.02 to 0.03, and read it again.",
        "look": "One point a year for 100 years: why is the answer not simply 100 percent more?",
        "more": "Which rate makes income about ten times as large in 100 years?",
        "code": "pm.growth(g=0.02, y0=1).plot()",
        "section": "1.1.2",
        "minutes": 4,
        "note": "Income begins at 1, so the number of year 100 says how many times income has multiplied. "
                "The dotted line shows growth without compounding: use it for the step Explain.",
    },
    {
        "title": "Two minutes about one country",
        "text": "Tell the story of one country with one graph and one number. Choose a country that you know, or one that you want to know.",
        "predict": "Write what you expect: did it come closer to the income of the United States, were its prices calm, and do most adults have a job?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and one question that you want this course to answer.",
        "open": True,
        "code": ['country = "Peru"\npm.facts.income_per_person(country, start=1950, form="relative").plot()',
                 "pm.facts.inflation(country, start=2000).plot()",
                 "pm.facts.employment_rate(country).plot()"],
        "section": "1.9",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "For the United States, the first graph does not work, because it is the country of comparison: these students write another name there. "
                "Keep the questions that students write: they show what the class wants to learn.",
    },
]
