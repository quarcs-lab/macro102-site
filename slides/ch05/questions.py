# The questions of the class on Chapter 5. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch05-the-solow-growth-model.html"

DECK = {
    "label": "Chapter 5",
    "title": "The Solow growth model",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch05/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book. Its people make one good. Each year they consume a part of it, "
             "and they turn the rest into tools, which are their capital. Some of the tools break every year.",
    # the sections of a chapter have no numbers, so the keys are words
    "sections": {
        "model": ("The basic Solow model", "the-basic-solow-model"),
        "diagram": ("The Solow diagram", "fig.-1-the-solow-diagram"),
        "output": ("The Solow diagram with output", "fig.-2-the-solow-diagram-with-output"),
        "steady": ("Solving the model", "solving-the-model"),
        "predict": ("What the model predicts", "what-the-model-predicts"),
        "saving": ("Output after a rise in the investment rate", "fig.-5-output-after-an-increase-in-the-investment-rate"),
        "wear": ("Output after a rise in the depreciation rate", "fig.-7-output-after-an-increase-in-the-depreciation-rate"),
        "people": ("The Solow diagram with population growth", "fig.-11-the-solow-diagram-with-population-growth"),
        "quake": ("The Solow diagram after an earthquake", "fig.-12-the-solow-diagram-after-an-earthquake"),
        "recovery": ("Output after an earthquake", "fig.-13-output-per-person-after-an-earthquake"),
        "capital": ("Capital across countries", "fig.-3-explaining-capital-across-countries"),
        "gap": ("Rich and poor countries, and investment", "key-numbers-how-much-of-the-richpoor-gap-is-due-to-investment"),
        "oecd": ("Growth in the OECD", "fig.-8-growth-rates-in-the-oecd"),
        "world": ("Growth around the world", "fig.-9-growth-rates-around-the-world"),
        "korea": ("Investment in South Korea and the Philippines", "fig.-10-investment-in-south-korea-and-the-philippines"),
        "america": ("South Korea and the United States", "key-numbers-korea-relative-to-the-united-states"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 1 to 5.** The Solow model of Chapter 5 with the numbers of Islandia, an imaginary country.",
        "**Questions 6, 7, and 8.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015).",
    ],
}

QUESTIONS = [
    {
        "title": "Islandia builds more tools",
        "text": "Islandia invests 40 percent of its output, and 10 percent of its capital wears out each year. It starts with capital of 2.7 per person.",
        "predict": "Where is capital per person after many years: near 4, near 8, near 16, or does it grow forever?",
        "do": "Run the cell, and press **Play**.",
        "look": "In the first year, investment is larger than depreciation. Does it stay larger when capital grows? Why?",
        "more": "Go back to the start, move **s** from 0.4 to 0.2, and press **Play** again. What does capital do now?",
        "code": "pm.solow(k0=2.7).plot()",
        "section": "diagram",
        "minutes": 4,
        "note": "This is the first question, so introduce Islandia: an imaginary island that makes one good, and turns a part of it into tools. "
                "Help with the first year: output is 2.7 to the power of 1/3, about 1.39. So investment is 0.56, and depreciation is 0.27. "
                "The graph has the Solow diagram and, beside it, output per person over 60 years.",
    },
    {
        "title": "A minister wants more investment",
        "text": "Islandia invests 40 percent of its output, and people consume 1.2 per person. A minister wants to invest 60 percent, for good.",
        "predict": "In the long run, does consumption per person rise to 1.5, stay at 1.2, or fall to 1.0?",
        "do": "Move the slider **s** from 0.4 to 0.6.",
        "look": "What happens to output per person? What is the extra output used for?",
        "more": "Which value of **s** gives the highest consumption per person?",
        "code": 'pm.solow().plot("output")',
        "section": "output",
        "minutes": 3,
        "note": "The graph shows the steady state only, so the question is about the long run. In the graph, consumption is the "
                "distance between the output curve and the investment curve at the steady state.",
    },
    {
        "title": "Two plans for Islandia",
        "text": "Plan 1 doubles the investment rate, from 0.4 to 0.8. Plan 2 doubles productivity, from 1 to 2. Today, output per person is 2.",
        "predict": "In the long run, how many times as large is output: 1.4, 2, or 2.8? Answer for each plan.",
        "do": "Move **s** to 0.8, and divide the new output by 2. Move **s** back to 0.4, move **A** to 2, and do the same.",
        "look": "Which plan is stronger? What does Islandia do with the extra output of Plan 2?",
        "more": "Set **A** back to 1, and **d** to 0.2. What happens?",
        "code": 'pm.solow().plot("output")',
        "section": "predict",
        "minutes": 3,
        "note": "The graph gives the level of output, and the prediction is a factor. "
                "So 2.83 for Plan 1 is not the 2.8 of the prediction: students must divide by 2.",
    },
    {
        "title": "Islandia saves more, for good",
        "text": "Islandia is in its steady state. This year it raises its investment rate from 40 to 50 percent, and keeps it there.",
        "predict": "How much higher is output per person after 60 years: 5, 12, or 25 percent? When is growth fastest: at the start, later, or never?",
        "do": "Move the slider **s** from 0.4 to 0.5.",
        "look": "The investment rate stays at 50 percent. Does the growth rate also stay the same? Why?",
        "more": "Move **s** to 0.3, as after a tax on investment. When does output fall fastest?",
        "code": 'pm.solow().plot("transition")',
        "section": "saving",
        "minutes": 4,
        "note": "Ask for a sketch first, with 60 years on the horizontal axis. Common sketches are a straight line that rises for ever, "
                "and a jump in the first year.",
    },
    {
        "title": "An earthquake",
        "text": "An earthquake destroys three quarters of the capital of Islandia. No person is hurt.",
        "predict": "By how much does output per person fall in that year: 10, 37, or 75 percent? Draw the path of the next 60 years.",
        "do": "Move the slider **k**, the capital of year 0, from 8 to 2.",
        "look": "Compare the parts of capital and of output that are lost. Which one is larger, and why?",
        "more": "Move **k** to 1, so that seven eighths of the capital are lost. Which part of output is left?",
        "code": 'pm.solow().plot("transition")',
        "section": "quake",
        "minutes": 4,
        "note": "The most common guess is 75 percent. Use the recipe of three steps: which curve moves? "
                "While they work, ask also in which years growth is fastest. "
                "The text above the graph gives the level of output in year 0, so students compare it with 2.",
    },
    {
        "title": "Do poor countries catch up?",
        "text": "In 1960, Portugal was poorer than Switzerland, and Burundi was far poorer than both. Look at growth until 2023.",
        "predict": "Which of the three grew fastest, and which slowest? Draw the cloud of 110 countries: income in 1960, and growth.",
        "do": "Run the cell, and choose each one under **Find a country**. Then look at the orange points: early members of the OECD, mostly rich countries.",
        "look": "In the model, a country far below its steady state grows fast. Do poor countries grow fast?",
        "more": "Press **Play** for later starting years. Does your answer change?",
        "code": 'pm.solow().plot("convergence")',
        "section": "world",
        "minutes": 4,
        "note": "Collect the order of the three countries first. Then ask for the slope of the cloud: falling, flat, or rising. "
                "The horizontal axis is income in the first year, on a ratio scale, and the vertical axis is growth.",
    },
    {
        "title": "South Korea and the Philippines",
        "text": "Both countries were poor in 1960. The model tells us to look at investment.",
        "predict": "Which of the two invested more in 1960? In which decade did South Korea invest the largest share of its GDP: the 1970s, the 1990s, or the 2010s?",
        "do": "Run the two cells: first investment, and then growth in each decade.",
        "look": "Use the Solow diagram: when was growth fastest in South Korea, and what happened to growth after that? Why?",
        "more": "Write **\"China\"** in the place of the Philippines, and run both cells again. What is different?",
        "code": ['countries = ["South Korea", "Philippines"]\npm.facts.investment_rate(countries, start=1960).plot()',
                 'pm.facts.income_per_person(countries, measure="Penn World Table", form="growth", start=1960, by="decade").plot()'],
        "section": "korea",
        "minutes": 4,
        "note": "This is the case of the first slide. The recipe helps: which curve moves, and where is the country compared with its new steady state? "
                "The growth rates here come from national prices, so their average is lower than the 6.0 and 2.5 percent of the first slide.",
    },
    {
        "title": "Two minutes about one country",
        "text": "Is your country poor or rich because of its investment, or because of its productivity? Use one graph and one number.",
        "predict": "Take one country, and write what you expect: does it invest more or less than South Korea, and in which decade did it grow fastest?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. The last one compares the prediction of the model with the data. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Indonesia"\npm.facts.investment_rate([country, "South Korea"], start=1960).plot()',
                 'pm.facts.income_per_person(country, measure="Penn World Table", form="growth", start=1960, by="decade").plot()',
                 'pm.solow(country=country).plot("data")'],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The last graph counts population growth too, so its number for South Korea differs a little from the one in the slides. "
                "It does not work for Venezuela, Cuba, or Afghanistan, because the data are missing or broken.",
    },
]
