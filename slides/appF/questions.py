# The questions of the class on Appendix F. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/appF-augmented-solow-growth-model.html"

DECK = {
    "label": "Appendix F",
    "title": "Augmented Solow growth model",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/appF/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book. Its output is measured per effective worker: "
             "without the growth that comes from new technology and from more workers.",
    "sections": {
        "F.1": ("Why augment the Solow model?", "f.1-why-augment-the-solow-model"),
        "F.3": ("The data of Mankiw, Romer, and Weil", "f.3-the-data-of-mankiw-romer-and-weil"),
        "F.4": ("From the steady state to a regression", "f.4-the-textbook-solow-model-from-the-steady-state-to-a-regression"),
        "F.5": ("Testing the textbook model", "f.5-testing-the-textbook-model"),
        "F.6": ("Adding human capital", "f.6-the-augmented-solow-model-adding-human-capital"),
        "F.7": ("The steady state with human capital", "f.7-simulation-the-steady-state-with-human-capital"),
        "F.8": ("Testing the augmented model", "f.8-testing-the-augmented-model"),
        "F.9": ("The transition after a rise in investment", "f.9-simulation-the-transition-after-a-rise-in-investment"),
        "F.10": ("Convergence: the theory and its speed", "f.10-convergence-the-theory-and-its-speed"),
        "F.11": ("Convergence in the data", "f.11-convergence-in-mrws-data"),
        "F.12": ("Catch-up between two countries", "f.12-simulation-catch-up-between-two-countries"),
        "F.13": ("Do the results hold today?", "f.13-do-mrws-results-hold-today"),
        "F.14": ("Go further", "f.14-go-further"),
        "F.15": ("Concluding remarks", "f.15-concluding-remarks"),
    },
    "sources": [
        "**Questions 1 and 4.** Mankiw, Romer, and Weil (1992): investment, population growth, and schooling from 1960 to 1985, and income in 1985, in 98 countries.",
        "**Questions 2, 3, 5, 6, and 7.** The Solow models of Appendix F with the numbers of Islandia, an imaginary country.",
        "**Question 8.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015); World Bank, World Development Indicators; Maddison Project Database.",
    ],
}

QUESTIONS = [
    {
        "title": "Twice the investment",
        "text": "From 1960 to 1985, some countries invested 10 percent of GDP, and others invested 20 percent. The graph has 98 countries.",
        "predict": "In 1985, how much richer were the countries with 20 percent, on average: 1.4, 2, or 3 times?",
        "do": "Run the cell. Read the black line at 10 percent, and then at 20 percent.",
        "look": "Tanzania invested almost 20 percent. How far is it from the line? What could the line leave out?",
        "more": "Write **\"Zambia\"** in the place of Tanzania. Did its high investment help?",
        "code": 'pm.facts.investment_and_income(country="Tanzania").plot()',
        "section": "F.3",
        "minutes": 3.5,
        "note": "Each step on both axes doubles the number, so the line is straight. Point at the marks for 10 and 20 percent. "
                "The text above the graph speaks of 1 percent more investment, which means 10.1 and not 11 percent of GDP.",
    },
    {
        "title": "Four times the investment in the model",
        "text": "Islandia, the imaginary country of the book, has only machines: beta, the share of human capital, is 0. It raises its investment from 10 to 40 percent of output.",
        "predict": "In the long run, how much larger is output: 1.2, 2, or 4 times?",
        "do": "Move the slider **s_K** from 0.10 to 0.40. Compare the two paths in year 150.",
        "look": "Investment is four times as large. Why is output not four times as large?",
        "more": "Now move **n** from 0.01 to 0.04: the population grows by 4 percent a year. What happens, and why?",
        "code": 'pm.augmented_solow(s_K=0.10, beta=0).plot("path")',
        "section": "F.4",
        "minutes": 3,
        "note": "This is the Solow model of Chapter 5 with population growth and new technology. Tell students to leave beta at 0. "
                "Hint for a quiet room: what does the tenth machine add, compared with the first one?",
    },
    {
        "title": "Schools count as capital",
        "text": "Without human capital, one percent more investment in machines raises output by 0.5 percent in the long run. Now output needs skills too, and a fixed part of output pays for schools.",
        "predict": "With beta = 0.3, what does one percent more investment in machines bring: 0.5, 0.7, or 0.9 percent?",
        "do": "Move the slider **beta** from 0 to 0.3.",
        "look": "The country only bought machines. How did it get more skills?",
        "more": "Move **beta** to 0.39. Why does the effect grow so fast?",
        "code": 'pm.augmented_solow(beta=0).plot("investment rate")',
        "section": "F.7",
        "minutes": 3.5,
        "note": "The gray curve is the model without human capital, and the blue one is the model with it. Beta is the share of human capital in income. "
                "The answer is in the first sentence above the graph after the slider has moved.",
    },
    {
        "title": "A better prediction for Tanzania?",
        "text": "In 1985, income in Tanzania was 710 dollars. A regression with investment and population growth predicts 3,098 dollars. "
                "Only 0.5 percent of the people of working age were in secondary school.",
        "predict": "With schooling in the regression, what is the prediction: about 2,000, 1,300, or 750 dollars?",
        "do": "Run the first cell, and then the second one. Compare the two predictions.",
        "look": "Do the other countries come closer to the line too? Do schools make a country rich, or is it the other way round?",
        "more": "Write **\"Philippines\"** in both cells. Does schooling help here?",
        "code": ['pm.facts.predicted_and_actual_income("Tanzania", model="Solow").plot()',
                 'pm.facts.predicted_and_actual_income("Tanzania", model="augmented Solow").plot()'],
        "section": "F.8",
        "minutes": 4,
        "note": "The horizontal axis has the true income, and the vertical axis has the prediction. The first cell repeats the number of the question. "
                "The dollars are the international dollars of 1985, for each person of working age.",
    },
    {
        "title": "Machines or schools?",
        "text": "Islandia invests 20 percent of output in machines and 10 percent in schools. Now it can invest 5 more percent of output, "
                "in one of the two. Both have the same share in income.",
        "predict": "Which plan gives more output in the long run: machines, schools, or are they equal?",
        "do": "Move **s_K** from 0.20 to 0.25. Move it back. Then move **s_H** from 0.10 to 0.15.",
        "look": "Compare output in year 150. Then read year 20: which part of the gain is there?",
        "more": "At which **s_K** do machines give as much as schools?",
        "code": 'pm.augmented_solow().plot("path")',
        "section": "F.9",
        "minutes": 4,
        "note": "Many students say that the plans are equal, because the two shares are equal. "
                "Ask them: 5 more percent of output, but how much is this compared with what the country does now?",
    },
    {
        "title": "Half of the way",
        "text": "Islandia starts at 80 percent of its steady state. Without human capital, half of the gap is gone after 17 years.",
        "predict": "With beta = 0.3, how many years does it take: about 10, about 17, or more than 30?",
        "do": "Move the slider **beta** from 0 to 0.3.",
        "look": "Human capital makes the country richer in the end. Why does it take longer to get there?",
        "more": "Move **n** from 0.01 to 0.03. Why is the way shorter when the population grows faster?",
        "code": 'pm.augmented_solow(beta=0).plot("speed")',
        "section": "F.10",
        "minutes": 3.5,
        "note": "The vertical axis compares output with its steady state, so 1 is the end of the way. The dot on each curve is the half-life. "
                "The text above the graph of question 5 has already named a half-life. Ask a student who has seen it for the reason, and not for the number.",
    },
    {
        "title": "A poor country that invests half as much",
        "text": "The rich country has an output of 5.56, its steady state. A poor country starts at 0.79. It has the same technology, "
                "but it invests half as much, in machines and in schools.",
        "predict": "Where does its output end: near 5.56, 2.78, or 1.39?",
        "do": "The cell has the rates of the rich country. Move **s_K** from 0.20 to 0.10, and **s_H** from 0.10 to 0.05.",
        "look": "Does it grow? What does it converge to?",
        "more": "Move **s_K** to 0.075 and **s_H** to 0.04. How much does it grow now?",
        "code": 'pm.augmented_solow(k0=1, h0=0.5).plot("path")',
        "section": "F.12",
        "minutes": 4,
        "note": "Let students say the end point first. Many say that a poor country grows fast, so it must catch up. "
                "The numbers are per effective worker: a country at its steady state still grows with technology, by 2 percent a year.",
    },
    {
        "title": "Two minutes about one country",
        "text": "Is one country as rich as its investment, its schooling, and its population growth say? Tell its story with one graph and one number.",
        "predict": "Take one country. How much of the income of the model does it have: almost all, half, or a quarter? Has it come closer to the United States since 1960?",
        "do": "Write its name in the first line, and run the three cells. Divide the income in the data by the income in the model.",
        "look": "Keep one graph. Write the fact, the number, and one thing that the model does not count and that could explain the difference.",
        "open": True,
        "code": ['country = "Peru"\npm.augmented_solow(country=country)',
                 'pm.augmented_solow(country=country).plot("data")',
                 'pm.facts.income_per_person(country, start=1960, form="relative").plot()'],
        "section": "F.15",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The second graph takes the shares of the model, one third each, and the same technology everywhere. So almost every country is poorer than the model says, and a typical one has about a quarter of the predicted income. "
                "The regression of question 4 is different: there, about half of the countries are richer than predicted. "
                "The graph leaves out countries that live from oil, such as Ecuador, and Venezuela, because hyperinflation broke its price data. "
                "The third graph compares with the United States, so students cannot choose the United States. Afghanistan has no data.",
    },
]
