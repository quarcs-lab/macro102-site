# The questions of the class on Appendix D. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/appD-growth-and-development-accounting.html"

DECK = {
    "label": "Appendix D",
    "title": "Growth and development accounting",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/appD/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "All questions use real countries. Productivity is total factor productivity (TFP): "
             "the part of output that machines, workers, and schooling do not explain.",
    "sections": {
        "D.1": ("Two questions, two methods", "d.1-two-questions-two-methods"),
        "D.2": ("Setup", "d.2-setup"),
        "D.3": ("The Penn World Table", "d.3-the-penn-world-table"),
        "D.4": ("Growth accounting: the theory", "d.4-growth-accounting-the-theory"),
        "D.5": ("Growth accounting for one economy", "d.5-growth-accounting-for-one-economy-step-by-step"),
        "D.6": ("Growth accounting for your countries", "d.6-growth-accounting-for-your-countries"),
        "D.7": ("Averages over periods and decades", "d.7-averages-over-periods-and-decades"),
        "D.8": ("Development accounting: the theory", "d.8-development-accounting-the-theory"),
        "D.9": ("Development accounting for your countries", "d.9-development-accounting-for-your-countries"),
        "D.10": ("How much do inputs explain?", "d.10-how-much-do-inputs-explain"),
        "D.11": ("Hours, labor shares, and natural resources", "d.11-robustness-hours-labour-shares-and-natural-resources"),
        "D.12": ("Go further", "d.12-go-further"),
        "D.13": ("Concluding remarks", "d.13-concluding-remarks"),
    },
    "sources": [
        "**All questions.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015).",
        "**Questions 5 and 6.** The method follows Hall and Jones (1999) and Caunedo (2021), as in Appendix D.",
    ],
}

QUESTIONS = [
    {
        "title": "Who counts the hours of work?",
        "text": "You want to know how much people produce in one hour, in many countries, since 1980. "
                "The Penn World Table has 185 countries.",
        "predict": "How many of them have data on hours of work in 1980: about 50, 100, or 150?",
        "do": "Run the cell. Point at 1980 on the line for hours of work, and then on the one for real GDP.",
        "look": "Which countries are probably missing? What does this do to your comparison?",
        "more": "Write **\"Sub-Saharan Africa\"** in the brackets after data_coverage. When do hours begin there?",
        "code": "pm.facts.data_coverage().plot()",
        "section": "D.3",
        "minutes": 3,
        "note": "The text above the graph names the numbers of 2023, and not those of 1980. "
                "Ask who counts hours in a country with many small farms and street sellers.",
    },
    {
        "title": "South Korea catches up with Mexico",
        "text": "In 1970, a worker in Mexico produced 66 percent of the output of a worker in the United States. In South Korea it was 12 percent.",
        "predict": "In which year did South Korea pass Mexico: about 1980, 1993, or 2005?",
        "do": "Run the cell. Find the year in which the two lines cross.",
        "look": "Did South Korea rise, did Mexico fall, or both? What do you want to know about them to explain it?",
        "more": "Write **\"China\"** as a third name in the list. Has China passed Mexico too?",
        "code": 'pm.facts.output_per_worker(["Mexico", "South Korea"], form="relative").plot()',
        "section": "D.3",
        "minutes": 3,
        "note": "Keep the reasons of the students on the board: more machines, more schooling, better firms, better government. "
                "The rest of the class sorts them into inputs and productivity.",
    },
    {
        "title": "The year of the pandemic",
        "text": "In 2020, the number of workers in the United States fell by 5.5 percent, and output fell by 2.2 percent. The stock of capital still grew.",
        "predict": "What happened to productivity in this year: about -3, 0, or +1 percent?",
        "do": "Run the cell. Then imagine that nobody had lost a job: move the slider **g_L** to 0.",
        "look": "Is this number about new ideas? What else can the leftover of one single year measure?",
        "more": "Write 2009 in the place of 2020, twice. Is that recession the same story?",
        "code": 'pm.growth_accounting(country="United States", start=2020, end=2020).plot()',
        "section": "D.5",
        "minutes": 4,
        "note": "Let students use the third line of the four steps: multiply the fall in workers by 0.67, and compare with the fall in output. "
                "With g_L at 0, output still falls by 2.2 percent, because the slider changes one number at a time.",
    },
    {
        "title": "Why did South Korea slow down?",
        "text": "Output in South Korea grew by 7.4 percent a year in the 1990s, and by only 2.0 percent a year from 2020 to 2023.",
        "predict": "Growth lost more than 5 points. Which part lost the most: capital, labor, or productivity?",
        "do": "Run the cell. Compare the bars of the 1990s and the 2020s. Then move the slider **alpha** from 0.33 to 0.40.",
        "look": "Does your answer change with alpha? Which part of the story stays the same?",
        "more": "Write **\"China\"** in the place of **\"South Korea\"**. Which part lost the most there?",
        "code": 'pm.growth_accounting(country="South Korea").plot("data")',
        "section": "D.7",
        "minutes": 4,
        "note": "alpha is the share of capital in income. Nobody knows it exactly, so a good study shows the result for more than one value. "
                "Students read the size of the bars: point at a bar to see its number.",
    },
    {
        "title": "Three reasons for a large gap",
        "text": "In 2023, a worker in Nigeria produced 8.5 percent of the output of a worker in the United States.",
        "predict": "Three terms multiply to this number: capital for each unit of output, human capital, and productivity. "
                   "Which one is the lowest, compared with the United States? Is one of them above 1?",
        "do": "Run the cell. Compare each bar with 1, the U.S. level.",
        "look": "Workers in Nigeria have few machines. Does the bar of capital agree? Why?",
        "more": "Write **\"Bolivia\"** in the place of **\"Nigeria\"**. Is capital above 1 there too?",
        "code": 'pm.development_accounting(country="Nigeria").plot()',
        "section": "D.9",
        "minutes": 4,
        "note": "Ask for three numbers on paper before anybody runs the cell. Many students expect capital to be the lowest. "
                "Remind the room that the term of capital compares capital with output, and not with workers.",
    },
    {
        "title": "What if schools teach less than we think?",
        "text": "In the data, a worker in India has 60 percent of the human capital of a U.S. worker. "
                "But the data count years in school, and not what students learn.",
        "predict": "Productivity explains 77 percent of the gap. At which human capital does it explain only half: 50, 40, or 32 percent?",
        "do": "Move the slider **h** down until productivity explains about 50 percent of the gap.",
        "look": "Output did not change. Why does productivity explain less now?",
        "more": "Move **h** back to 0.60, and **alpha** to 0.50. Does productivity explain more now?",
        "code": 'pm.development_accounting(country="India").plot()',
        "section": "D.12",
        "minutes": 4,
        "note": "The text above the graph gives two shares. Use the first one, the measure of the book. "
                "This is a test of the result: how wrong must the data be before the conclusion changes? "
                "Ask at the end how else we can measure skills.",
    },
    {
        "title": "Fifty years of income gaps",
        "text": "Since 1970, the gap in schooling between poor countries and the United States has become smaller.",
        "predict": "What happened to the part of productivity in the income gap of a typical country: did it fall, stay, or rise?",
        "do": "Run the cell. Follow the line of productivity from 1970 to 2023.",
        "look": "The three parts always add up to 100 percent. Can the line alone say if productivity itself became better or worse?",
        "more": "Write **\"measures\"** in the place of **\"over time\"**. Is it the same story when we count hours?",
        "code": 'pm.facts.sources_of_income_gaps().plot("over time")',
        "section": "D.10",
        "minutes": 3,
        "note": "The typical country is the median: half of the countries are above it, and half are below.",
    },
    {
        "title": "Two minutes about one country",
        "text": "Tell the story of one country with one graph and one number. Did it catch up with the United States, and where did its growth come from?",
        "predict": "Take one country, and write what you expect: did it come closer to the United States since 1970? What was more important, machines, workers, or productivity?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Peru"\npm.facts.output_per_worker(country, form="relative").plot()',
                 'pm.facts.sources_of_growth(country, by="decade").plot()',
                 "pm.development_accounting(country=country).plot()"],
        "section": "D.13",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The United States does not work, because it is the other country of the graphs. Venezuela and many small countries "
                "have no data for at least one of the three graphs. Then students take a neighbor, or use the other graphs.",
    },
]
