# The questions of the class on Appendix G. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/appG-growth-and-institutions.html"

DECK = {
    "label": "Appendix G",
    "title": "Growth and institutions",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/appG/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "The models show 64 imaginary islands, such as Islandia, the island country of the book. "
             "The data are the ones of Acemoglu, Johnson, and Robinson (2001). "
             "The word institutions means the rules of a society. Here, it means how safe private property is.",
    "sections": {
        "G.1": ("Why institutions?", "g.1-why-institutions"),
        "G.3": ("Model overview", "g.3-model-overview"),
        "G.3.1": ("Institutions in the growth model", "g.3.1-institutions-in-the-growth-model"),
        "G.3.2": ("Why a simple regression can mislead", "g.3.2-why-a-simple-regression-can-mislead"),
        "G.3.3": ("An instrument", "g.3.3-an-instrument"),
        "G.4": ("Simulation: when OLS fails and IV works", "g.4-simulation-when-ols-fails-and-iv-works"),
        "G.5": ("The data", "g.5-the-data-of-acemoglu-johnson-and-robinson"),
        "G.6": ("The simple regression", "g.6-the-naive-ols-benchmark"),
        "G.7": ("The instrument: settler mortality", "g.7-the-instrument-settler-mortality"),
        "G.8": ("The estimate with the instrument", "g.8-the-2sls-estimate"),
        "G.9": ("OLS against IV", "g.9-ols-against-iv-what-the-gap-means"),
        "G.9.1": ("What the coefficient means", "g.9.1-what-the-coefficient-means"),
        "G.10": ("Discussion and limits", "g.10-discussion-and-limits"),
        "G.12": ("Concluding remarks", "g.12-concluding-remarks"),
    },
    "sources": [
        "**Questions 1, 2, 6, 7, and 8.** Acemoglu, Johnson, and Robinson (2001), replication files: "
        "income per person in 1995 (World Bank), protection of property from 1985 to 1995 (Political Risk Services), "
        "and the mortality of settlers in colonial times.",
        "**Questions 3, 4, and 5.** The model of Appendix G with 64 imaginary islands.",
    ],
}

QUESTIONS = [
    {
        "title": "One more point of safe property",
        "text": "A rating firm gave each country a score from 1985 to 1995: 0 if the government could easily take private property, "
                "and 10 if property was safe.",
        "predict": "One more point goes with how much more income per person: 10, 30, or 70 percent?",
        "do": "Run the cell, and read the first sentence. Then compare the income of Nigeria with the line.",
        "look": "Why can two countries with the same score have very different incomes?",
        "more": "Write **\"Bolivia\"** in the place of Nigeria. The scores are almost the same. And the incomes?",
        "code": 'pm.facts.institutions_and_income(country="Nigeria").plot()',
        "section": "G.5",
        "minutes": 4,
        "note": "Income is on a ratio scale, so equal steps up are equal percentages. "
                "The rating comes from Political Risk Services, a firm that rates countries for investors.",
    },
    {
        "title": "Only the countries of one region",
        "text": "The 111 countries of question 1 differ in many things, and not only in their rules. "
                "Countries of one region have more in common.",
        "predict": "Take only sub-Saharan Africa. One more point goes with how much more income: about 0, 30, or 70 percent?",
        "do": "Run the cell, and compare it with question 1.",
        "look": "What is in the line of the whole world that is not in the line of one region?",
        "more": "Write **\"Latin America and Caribbean\"** in the cell. Is the answer closer to the world?",
        "code": 'pm.facts.institutions_and_income("Sub-Saharan Africa").plot()',
        "section": "G.6",
        "minutes": 3,
        "note": "The region is a simple way to hold a part of geography and history constant. It does not hold everything constant.",
    },
    {
        "title": "Two ways to a higher income",
        "text": "On the islands, safe property raises productivity (phi) and the investment rate (psi). Both effects are 0.5.",
        "predict": "One of the two effects rises to 0.7. Which one adds more to the effect on income: phi, psi, or both the same?",
        "do": "Move **phi** from 0.5 to 0.7, and read the true effect. Move it back, and do the same with **psi**.",
        "look": "Think of the Solow model. What happens to capital when productivity rises?",
        "more": "Set **phi** to 0. What is left of the true effect?",
        "code": "pm.institutions(confound=0, noise=0).plot()",
        "section": "G.3.1",
        "minutes": 3,
        "note": "Students read only the first sentence above the graph, the true effect. "
                "Two sliders stay at zero here, confound and noise. They are for the next questions.",
    },
    {
        "title": "A rating with errors",
        "text": "Nobody sees how safe property really is. A firm gives a score: by chance it is too high for some islands and too low for others.",
        "predict": "The true effect is 1. With errors in the score, what does the simple regression find: 0.5, 1, or 1.5?",
        "do": "Move the slider **noise** from 0 to 1.",
        "look": "Look at the islands with the highest scores. Do all of them have good rules, or did some have luck?",
        "more": "Set **noise** and **confound** (a healthy climate) to 0.5. What does it find, and would you trust it?",
        "code": "pm.institutions(confound=0, noise=0).plot()",
        "section": "G.3.2",
        "minutes": 4,
        "note": "A common answer is 1, because errors by chance seem to cancel. They cancel in an average, but not in a slope. "
                "Hint for a quiet room: the errors make the cloud wider from left to right. What happens to a line through it?",
    },
    {
        "title": "The old fevers and the bad score",
        "text": "The true effect is 1. The rating has larger errors now, and the simple regression finds only 0.29.",
        "predict": "Which slope becomes flatter with the bad score: the first stage, the reduced form, both, or neither?",
        "do": "Move the slider **noise** from 1 to 2, and watch both slopes and their ratio.",
        "look": "What do the errors have to do with the old fevers? What does this mean for the ratio?",
        "more": "Set **noise** back to 1, and move **strength** to 0.1. What does the text above the graph warn about?",
        "code": 'pm.institutions().plot("instrument")',
        "section": "G.3.3",
        "minutes": 4,
        "note": "The left graph is the first stage, and the right graph is the reduced form. "
                "Here confound is 0.5, so the simple regression has two mistakes at the same time. "
                "Students write the prediction before they run the cell, because the text above the graph names the ratio at once.",
    },
    {
        "title": "Settlers of the past, rules of today",
        "text": "Settlers died at very different rates in the colonies. "
                "We compare these deaths with the safety of property from 1985 to 1995.",
        "predict": "The story says: more deaths then, less safe property today. Inside sub-Saharan Africa alone, is this line steeper, the same, or flat?",
        "do": "Run the first cell for all 64 former colonies, and then the second one.",
        "look": "Which countries give the first line its slope? What do you lose when you look at one region?",
        "more": "Write **\"Latin America and Caribbean\"** in the second cell. Is there a clear line?",
        "code": ["pm.facts.settler_mortality_and_institutions().plot()",
                 'pm.facts.settler_mortality_and_institutions("Sub-Saharan Africa").plot()'],
        "section": "G.7",
        "minutes": 4,
        "note": "The story tells the sign of the first line. The prediction is about the second one. The horizontal axis is a ratio scale: each step multiplies the deaths. "
                "The interval in the text says how sure we can be. If it includes zero, the data show no clear slope.",
    },
    {
        "title": "From old deaths to incomes of today",
        "text": "One more log point of deaths (2.7 times as many) goes with 0.61 points less protection. "
                "The simple regression says: one point is worth 0.52 in log income.",
        "predict": "If both numbers are right, by how much is log income lower: 0.3, 0.6, or 0.9?",
        "do": "Run the cell. The percent in the first sentence is the slope in logs. Divide it by 0.61.",
        "look": "Compare your ratio with 0.52. Which mistake could explain the difference?",
        "more": "Write **country=\"Ethiopia\"** between the first brackets. How far from the line is it?",
        "code": "pm.facts.settler_mortality_and_income().plot()",
        "section": "G.7",
        "minutes": 4,
        "note": "The prediction is one multiplication: 0.61 times 0.52. With two ratio scales, "
                "\"1 percent more deaths goes with x percent less income\" is the slope of log income on log mortality.",
    },
    {
        "title": "Two minutes about one former colony",
        "text": "Tell the story of one of the 64 former colonies, with one graph and one number.",
        "predict": "Take a country, and write what you expect: is its property safer than the line says, and is it richer than the line says?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and one thing about the country that the line does not know.",
        "open": True,
        "code": ['country = "Brazil"\npm.facts.institutions_and_income(country=country).plot()',
                 "pm.facts.settler_mortality_and_institutions(country=country).plot()",
                 "pm.facts.settler_mortality_and_income(country=country).plot()"],
        "section": "G.12",
        "minutes": 3,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "All 64 former colonies of the sample work. For other countries, such as Japan, only the first cell works. "
                "Ask for careful words: \"goes with\", and not \"causes\".",
    },
]
