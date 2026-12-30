# The questions of the class on Appendix E. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/appE-growth-and-convergence-across-countries.html"

DECK = {
    "label": "Appendix E",
    "title": "Growth and convergence across countries",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/appE/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book. All other countries in this notebook are real.",
    "sections": {
        "E.1": ("Why convergence?", "e.1-why-convergence"),
        "E.2": ("From the Solow model to a convergence regression", "e.2-from-the-solow-model-to-a-convergence-regression"),
        "E.3": ("The data", "e.3-the-data-84-countries-19602019"),
        "E.4": ("Do poor countries grow faster?", "e.4-β-convergence-do-poor-countries-grow-faster"),
        "E.5": ("A structural break", "e.5-a-structural-break-at-2000"),
        "E.6": ("From the slope to the speed", "e.6-from-the-slope-to-the-speed-the-ols-route"),
        "E.8": ("Rolling windows", "e.8-rolling-windows-when-did-convergence-start"),
        "E.9": ("Are incomes becoming more equal?", "e.9-σ-convergence-are-incomes-becoming-more-equal"),
        "E.10": ("Why β-convergence is not enough", "e.10-why-β-convergence-is-not-enough"),
        "E.11": ("The spread over time", "e.11-σ-over-time"),
        "E.12": ("Every start and end year", "e.12-convergence-heatmaps-every-start-and-end-year"),
        "E.13": ("Discussion and summary", "e.13-discussion-and-summary"),
        "E.14": ("Concluding remarks", "e.14-concluding-remarks"),
    },
    "sources": [
        "**Questions 1 and 2.** The Solow model of Appendix E with the numbers of Islandia, an imaginary country.",
        "**Questions 3, 4, and 6.** Penn World Table 10.0 (Feenstra, Inklaar, and Timmer 2015): 84 countries, 1960 to 2019.",
        "**Question 5.** Penn World Table 11.0: 30 members of the OECD.",
        "**Question 7.** The Solow model of Chapter 5, with investment and population of Bolivia from the Penn World Table 11.0.",
        "**Question 8.** Penn World Table 10.0 for the first graph, and 11.0 for the other two.",
    ],
}

QUESTIONS = [
    {
        "title": "More people, every year",
        "text": "Islandia is an imaginary country below its steady state. Its population grows by 1 percent a year, and half of the gap closes in 13 years. Now it grows by 3 percent.",
        "predict": "How many years does half of the gap take now: 10, 13, or 16?",
        "do": "Move the slider **n** from 0.01 to 0.03. Read the half-life near the steady state.",
        "look": "What happens to the machines when more people work? Does the speed alone say if this is good?",
        "more": "Put **n** back, and move **g** to 0.04. Why is the answer the same?",
        "code": "pm.convergence().plot()",
        "section": "E.2",
        "minutes": 3,
        "note": "Output per effective worker is output per worker after we take out the progress of technology. The graph compares it with the steady state, which is 1. "
                "The text above the graph gives two half-lives. Students need the first one, near the steady state. The second one is for the start at three quarters.",
    },
    {
        "title": "A slower world",
        "text": "In Islandia, 5.3 percent of the gap closes each year. Many studies of real countries find about 2 percent.",
        "predict": "Which share of capital in income brings the model to 2 percent: one half, two thirds, or three quarters? Use the last lines of the slide before.",
        "do": "Move the slider **alpha** until the speed is 0.02.",
        "look": "In the data, machines and buildings earn about one third of income. What else could count as capital?",
        "more": "Keep this value, and move **n** to 0.03. How fast is the economy now?",
        "code": 'pm.convergence().plot("speed")',
        "section": "E.2",
        "minutes": 4,
        "note": "Help with the algebra: 1 minus alpha, times 0.08, must be 0.02. So 1 minus alpha is 0.02 divided by 0.08.",
    },
    {
        "title": "Start in 1990",
        "text": "From 1960 to 2019, the line of the 84 countries is flat. Now we measure growth from 1990 to 2019.",
        "predict": "Does the line rise, fall, or stay flat? What would each case say about poor countries?",
        "do": "Pull the slider beside **Play** to 1990. Read the text above the graph.",
        "look": "One line is an average of many years. What could it hide?",
        "more": "Try other first years, one by one. For which of them does the text say that poorer countries grew faster?",
        "code": 'pm.convergence().plot("countries", country="China")',
        "section": "E.4",
        "minutes": 4,
        "note": "The horizontal axis is income in the first year on a ratio scale, and the vertical axis is growth until 2019. "
                "A line that falls means that poorer countries grew faster. China has its name in the graph, and students can find another country in the list.",
    },
    {
        "title": "The best years of catching up",
        "text": "Among all first years, 2008 gives the fastest catch-up until 2019. A half-life is about 69 divided by the speed in percent.",
        "predict": "At this speed, how many years does it take to close half of the gaps: 15, 35, or 130?",
        "do": "Pull the slider beside **Play** to 2008. Read the speed, and divide 69 by it.",
        "look": "Compare your number with the 13 years of Islandia. What could explain the difference?",
        "more": "Do the same for the first year 2005. How many more years does it take?",
        "code": 'pm.convergence().plot("countries", country="Ethiopia")',
        "section": "E.6",
        "minutes": 4,
        "note": "The number 69 is 100 times the logarithm of 2. Let students say the two speeds of Act I again: 5.3 percent in the model, and 2 percent in many studies.",
    },
    {
        "title": "A club of rich countries",
        "text": "The OECD is a club of mostly rich countries. We measure the growth of 30 members until 2019.",
        "predict": "Did its poorer members grow faster? If yes, does half of the gap close in 13, 50, or 190 years?",
        "do": "Run the cell. Read the period from 1960, and compare its bar with the dashed line (2 percent).",
        "look": "The list has the members of today. Who is missing from it, and what does this do to the result?",
        "more": "Write **\"Latin America and Caribbean\"** in the place of **\"OECD\"**. Is this a club too?",
        "code": 'pm.facts.speed_of_convergence("OECD", end=2019).plot()',
        "section": "E.4",
        "minutes": 4,
        "note": "The thin lines are intervals of 95 percent. They are wide, because 30 countries are few. Give the room one minute for the last step: "
                "it is the most important one, and few students see it alone.",
    },
    {
        "title": "A world without surprises",
        "text": "From 2000 to 2019, poorer countries grew faster. But the variance fell only from 1.89 to 1.76. A surprise is growth that income in 2000 does not explain.",
        "predict": "Suppose that no country had a surprise. What is the variance in 2019: 0.92 as in 1960, 1.65, or 1.76?",
        "do": "Pull the slider beside **Play** to 2000. Look at the end of the dotted line.",
        "look": "Some surprises are good, and others are bad. What does each kind do to the distance between countries?",
        "more": "Start in 1990. What did catch-up do, and what did surprises do?",
        "code": 'pm.convergence().plot("dispersion")',
        "section": "E.9",
        "minutes": 4,
        "note": "The page calls the surprises new shocks. The dotted line shows the way of the variance without them, and the other line is the data. "
                "Ask for examples: a war, a new mine, a good reform, a bank crisis.",
    },
    {
        "title": "Bolivia invests twice as much",
        "text": "From 2000 to 2019, Bolivia invested 15 percent of its GDP. Suppose that it invests 30 percent from now on, forever.",
        "predict": "In the long run, is GDP per person about 1.4, 2, or 4 times as high as without this change?",
        "do": "Move the slider **s** to 0.3. Compare year 0 with year 60.",
        "look": "Growth is fast at first, and then it stops. Why? Is this enough to catch up with the United States?",
        "more": "Run the cell again, and move **A** (productivity) to 1.3. What is different in year 0?",
        "code": 'pm.solow(country="Bolivia", start=2000, end=2019).plot("transition")',
        "section": "E.13",
        "minutes": 4,
        "note": "This is the Solow model of Chapter 5, without progress of technology. So the line shows only what investment adds. "
                "The economy begins in its steady state with the old investment rate.",
    },
    {
        "title": "Two minutes about one country",
        "text": "Did one country catch up with the United States between 1960 and 2019? Tell its story with one graph and one number.",
        "predict": "Take one country, and write what you expect: did it come closer, and did it invest more or less than the United States?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Peru"\npm.convergence(country=country).plot("data")',
                 'pm.facts.income_per_person(country, start=1960, end=2019, form="relative", measure="Penn World Table").plot()',
                 'pm.facts.investment_rate([country, "United States"], start=1960).plot()'],
        "section": "E.14",
        "minutes": 3,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The first graph has only the 84 countries of the appendix. Oil producers, very small countries, and countries without data since 1960 are not in it, "
                "for example Vietnam and Poland. The other two graphs have them, and begin with the first year of their data. "
                "The United States does not work, because the other two graphs compare with it.",
    },
]
