# The questions of the class on Chapter 21. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch21-parting-thoughts.html"

DECK = {
    "label": "Chapter 21",
    "title": "Parting thoughts",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch21/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "This is the last class. There is no new model: you choose among the models that you know. "
             "Three questions are about Japan, and three are about Islandia, the imaginary country of the book. "
             "The last one is about a country of your choice.",
    # the lessons of the chapter have long titles, so the keys are words
    "sections": {
        "overview": ("Model overview", "model-overview"),
        "ideas": ("Ideas, the Romer model, and the combined model", "long-run-ideas-the-romer-model-and-the-combined-model"),
        "asad": ("Stabilization and AS/AD", "short-run-stabilization-and-the-asad-framework"),
        "budget": ("The government and the open economy", "the-government-and-the-open-economy"),
        "levels": ("Lesson 1: living standards", "lesson-1-capital-skills-hours-and-ideas-set-living-standards"),
        "growth": ("Lesson 2: transition dynamics", "lesson-2-transition-dynamics-explain-differences-in-growth-rates"),
        "catchup": ("Income relative to the United States", "fig.-1-income-relative-to-the-united-states-since-1950"),
        "money": ("Lesson 3: money and inflation", "lesson-3-in-the-long-run-money-drives-inflation-and-real-forces-drive-output"),
        "phillips": ("The U.S. Phillips curve", "fig.-2-the-u.s.-phillips-curve"),
        "trust": ("Lesson 5: credibility", "lesson-5-a-credible-central-bank-stabilizes-output-as-well-as-inflation"),
        "open": ("Open questions at the frontier", "open-questions-at-the-frontier"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Question 1.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015): output, capital, and schooling for each worker. "
        "The income per person of Japan comes from the Maddison Project Database 2023 (Bolt and van Zanden 2024).",
        "**Questions 2, 4, and 5.** The models of Chapters 6 and 13 with the numbers of Islandia, an imaginary country.",
        "**Question 3.** OECD, Economic Outlook: short-run output.",
        "**Question 6.** The debt equation of Chapter 18. IMF, World Economic Outlook, and World Bank, World Development Indicators.",
        "**Question 7.** The databases of questions 1, 3, and 6, and money growth and inflation from the World Bank.",
    ],
}

QUESTIONS = [
    {
        "title": "What fell behind in Japan?",
        "text": "In 1991, income per person in Japan was 85 percent of the one in the United States. In 2022, it was 65 percent. "
                "The model of production has three parts: capital, schooling, and productivity.",
        "predict": "Which part fell behind the United States after 1991? Choose one, and write your reason.",
        "do": "Run the cell. Then write 2022 in the place of 1991, and run it again.",
        "look": "Which part moved the most, and in which direction? What could be behind it?",
        "more": "Write 1970. Which part helped Japan the most to catch up until 1991?",
        "code": 'pm.development_accounting(country="Japan", year=1991).plot()',
        "section": "levels",
        "minutes": 4,
        "note": "The graph counts output per worker, and not per person, so its numbers are a little lower: 76 percent and not 85. "
                "Each part compares Japan with the United States: 1 means equal. The three parts multiply to output per worker.",
    },
    {
        "title": "Two ministers who want growth",
        "text": "Output per person in Islandia grows by 3 percent a year. One minister wants to invest 10 percent of output, not 5. "
                "Another one wants population growth of 4 percent, not 3.",
        "predict": "Which plan still makes growth clearly faster after 60 years: the first, the second, or both?",
        "do": "Move **s** from 0.05 to 0.1, and look at year 60. Move it back. Then move **n** to 0.04.",
        "look": "Which plan belongs to the Solow model, and which one to the Romer model? Why?",
        "more": "More researchers: move **l** to 0.2. Like which plan?",
        "code": 'pm.solow_romer().plot("growth")',
        "section": "ideas",
        "minutes": 4,
        "note": "The graph shows growth, and not income. Say this before students start. In this model a country uses only its own ideas.",
    },
    {
        "title": "Was it one long recession?",
        "text": 'A student says: "Japan fell behind because it was in a recession for thirty years." '
                "Its income fell by 20 points compared with the United States.",
        "predict": "From 1992 to 2022, how far below potential was output on average: 0.3, 5, or 20 percent?",
        "do": "Run the cell. Count the years below zero, and guess the average.",
        "look": "How much of the 20 points can a short-run model explain? Which model explains the rest?",
        "more": "Write **\"Italy\"** in the place of **\"Japan\"**. It fell from 73 to 62 percent. Does the short run explain more there?",
        "code": 'pm.facts.short_run_output("Japan", start=1992, end=2022).plot()',
        "section": "overview",
        "minutes": 3,
        "note": "Short-run output is the distance from potential output, in percent. A boom is above zero. The library prints the highest and the lowest year, but not the average.",
    },
    {
        "title": "One inflation, two stories",
        "text": "Inflation in Islandia rises from 2 to 3 percent. One newspaper says: people spend too much. "
                "Another one says: oil became expensive.",
        "predict": "Inflation is the same in both stories. Is output also the same in year 1? Draw both paths.",
        "do": "Move **a** from 0 to 2: people spend more. Move it back. Then move **o** from 0 to 2: oil.",
        "look": "The central bank sees only inflation. Which other number does it need, and why?",
        "more": "Compare year 2 in the two stories. Does the cause still matter?",
        "code": 'pm.as_ad().plot("path")',
        "section": "asad",
        "minutes": 4,
        "note": "Let two neighbors work together: one moves a, the other one moves o, and then they compare the two graphs. Both shocks last one year.",
    },
    {
        "title": "The president wants a boom",
        "text": "Elections are near in Islandia. The president asks the central bank for a higher target of inflation: 4 percent, and not 2.",
        "predict": "How long does output stay above potential: one year, a few years, or for ever? And how long is inflation higher?",
        "do": "Move the slider **pi_bar** from 2 to 4.",
        "look": "The graph holds two results of this course. Which part is the short run, and which part is the long run?",
        "more": "Move **pi_bar** to 6. Does the president get a longer boom, or only a larger one?",
        "code": 'pm.as_ad(pi_start=2).plot("path")',
        "section": "asad",
        "minutes": 4,
        "note": "Take a vote on the first half of the prediction before students touch the slider. In this model people expect the inflation of last year.",
    },
    {
        "title": "Two ways to a smaller debt in Japan",
        "text": "From 2000 to 2024, government debt in Japan rose from 119 to 214 percent of GDP. "
                "GDP in yen grew 0.7 percent a year, and the deficit before interest was 4.5 percent.",
        "predict": "What keeps the debt smaller: growth of 2 percent, a deficit of 2.6 percent, or both the same?",
        "do": "Move **g** to 0.02, and note the debt in 2024. Move it back to 0.0066. Then move **d** to 2.6.",
        "look": "GDP in yen grows with output and with prices. Which model explains each?",
        "more": "Change both. Where is the debt?",
        "code": 'pm.government_debt(country="Japan").plot("data")',
        "section": "budget",
        "minutes": 4,
        "note": "The slider g is the growth of nominal GDP: 0.02 is 2 percent. The black line uses averages of all years, so it ends at 221 percent and not at 214. "
                "Compare the black lines with each other.",
    },
    {
        "title": "Two minutes about your country",
        "text": "Choose one country and one question about it. Answer the question with one model, one graph, and one number.",
        "predict": "Write the question first, for example: why is it poorer than the United States? Then write which model you will open, and why.",
        "do": "Write the name in the first line, and run the cell. Then run only **one** of the three other cells: the one of your model.",
        "look": "Write what the model explains, with its number, and what it leaves open.",
        "open": True,
        "code": ['country = "South Korea"\npm.facts.income_per_person(country, start=1950, form="relative").plot()',
                 '# Why is it richer or poorer than the United States?\npm.development_accounting(country=country).plot()',
                 '# Why did prices rise so fast, or so slowly?\npm.quantity_theory(country=country).plot("data")',
                 '# Did booms raise inflation?\npm.phillips_curve(country=country).plot("data")'],
        "section": "end",
        "minutes": 5,
        "note": "Start it in class and let students finish at home. If there is time, three students present, two minutes each. "
                "The United States does not work in the second cell, because it is the other country of the comparison. "
                "The third cell has no money growth for Argentina, Canada, Taiwan, and countries of the euro such as Germany. "
                "The fourth cell does not work for Argentina and Taiwan.",
    },
]
