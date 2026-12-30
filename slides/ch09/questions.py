# The questions of the class on Chapter 9. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch09-an-introduction-to-the-short-run.html"

DECK = {
    "label": "Chapter 9",
    "title": "An introduction to the short run",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch09/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book. Potential output is what an economy can produce year after year. "
             "Short-run output is the distance between output and potential output, in percent.",
    # the sections of the chapter have long names, so the keys are words
    "sections": {
        "trend": ("Potential output and short-run output", "trend-and-cycle-potential-output-and-short-run-output"),
        "working": ("Working with the definitions", "working-with-the-definitions"),
        "wave": ("Economic fluctuations and short-run output", "fig.-1-economic-fluctuations-and-short-run-output"),
        "gdp": ("Real GDP in the United States, actual and potential", "fig.-2-u.s.-real-gdp-actual-and-potential"),
        "gap": ("Economic fluctuations in the United States", "fig.-3-u.s.-economic-fluctuations"),
        "vintages": ("The troughs in two data vintages", "key-numbers-the-troughs-in-two-data-vintages"),
        "agencies": ("Two agencies, two estimates", "key-numbers-two-agencies-two-estimates"),
        "cost": ("What does a recession cost?", "key-numbers-what-does-a-recession-cost"),
        "jobs": ("Changes in employment in the United States", "fig.-4-changes-in-u.s.-employment"),
        "inflation": ("Inflation in the United States", "fig.-5-inflation-in-the-united-states"),
        "phillips": ("The Phillips curve", "the-phillips-curve"),
        "solving": ("Solving the model", "solving-the-model"),
        "volcker": ("The Volcker disinflation", "how-the-short-run-model-works-the-volcker-disinflation"),
        "measure": ("Measuring the Phillips curve", "fig.-7-measuring-the-phillips-curve"),
        "boom": ("The Phillips curve and the booming economy", "fig.-9-the-phillips-curve-and-the-booming-economy"),
        "okun": ("The law of Okun", "okuns-law"),
        "law": ("Working with the law", "working-with-the-law"),
        "okundata": ("The law of Okun in the United States", "fig.-8-okuns-law-for-the-u.s.-economy"),
        "preview": ("A preview of the full short-run model", "a-preview-of-the-full-short-run-model"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 1 and 2.** U.S. Bureau of Economic Analysis, through FRED; U.S. Congressional Budget Office.",
        "**Question 3.** U.S. Bureau of Labor Statistics, through FRED.",
        "**Questions 4, 5, and 6.** The models of Chapter 9 with the numbers of Islandia, an imaginary country.",
        "**Question 7.** OECD, Economic Outlook, and Quarterly National Accounts.",
        "**Question 8.** International Monetary Fund, World Economic Outlook; Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015); World Bank, World Development Indicators.",
    ],
}

QUESTIONS = [
    {
        "title": "After the Great Recession",
        "text": "In the United States, the Great Recession ended in June 2009. After that, GDP grew every year until 2019.",
        "predict": "In which year was output back at potential: 2010, 2013, or 2018?",
        "do": "Run the cell. Follow the line after 2009 to the place where it crosses zero.",
        "look": "Output grew in all these years. Why did the gap close when it did, and not earlier or later?",
        "more": "Write 1979 in the place of 2005. How long was output below potential in the 1980s?",
        "code": 'pm.facts.short_run_output("United States", start=2005, end=2019).plot()',
        "section": "gap",
        "minutes": 3,
        "note": "Say what the date means: a recession is dated as over at the lowest point. The gray areas of the graph are recessions. "
                "Zero on the graph is output at potential.",
    },
    {
        "title": "The spring of 2020, seen twice",
        "text": "In 2023, the official data said that U.S. output in the spring of 2020 was 10.4 percent below potential.",
        "predict": "What do the data of today say about the same three months: the same number, a deeper slump, or a milder one?",
        "do": "Run the cell. Compare the two lines in the spring of 2020, and then in the summer of 2022.",
        "look": "The spring of 2020 is over. How can its number still change?",
        "more": "Read only the line of 2023. In which year was output back at potential after the Great Recession?",
        "code": 'pm.facts.short_run_output(measure=["latest", "as seen in 2023"], start=2007).plot()',
        "section": "vintages",
        "minutes": 3,
        "note": "Hint for a quiet room: the gap needs two numbers, output and potential output. Which of the two can we see?",
    },
    {
        "title": "Inflation after a deep slump",
        "text": "In 1980, prices in the United States rose by 13.5 percent. In 1982, output was 6.2 percent below potential.",
        "predict": "What was inflation in 1983: 15, 9, or 3 percent?",
        "do": "Run the cell. Read the numbers of 1980 and of 1983.",
        "look": "In 1982, many firms had empty factories and few customers. What does such a firm do with its prices?",
        "more": "Write 1988 and 1994 in the place of the two years. What did inflation do after the recession of 1990?",
        "code": 'pm.facts.inflation("United States", start=1976, end=1986).plot()',
        "section": "inflation",
        "minutes": 3,
        "note": "Some students say that a bad time brings high prices, and others say that weak demand slows them. Let both sides speak before the test.",
    },
    {
        "title": "A boom for five years",
        "text": "Inflation in Islandia is 2 percent, and output is at potential. Then the government holds output 3 percent above potential for five years. The slope of the Phillips curve is 1/3.",
        "predict": "What is inflation in year 5: 3, 7, or 17 percent? And in year 10, long after the boom?",
        "do": "Move the slider **Y_tilde** from 0 to 3.",
        "look": "The boom is over after year 5. What does inflation do then, and why?",
        "more": "Firms react more to the boom: move **ν** to 0.66. What is inflation in year 5 now?",
        "code": 'pm.phillips_curve(nu=1/3).plot("path")',
        "section": "solving",
        "minutes": 4,
        "note": "The most common wrong answer is 3 percent: students read the curve as a rule for the level of inflation. "
                "The sentence above the graph asks another question at the start. Tell the room to go straight to the slider.",
    },
    {
        "title": "A fast plan and a slow plan",
        "text": "Inflation in Islandia is 6 percent, and the central bank wants 4 percent. Plan A: output 6 percent below potential for one year. Plan B: only 2 percent, but longer.",
        "predict": "How many years does plan B need: 2, 3, or 5? Which plan loses more output?",
        "do": "Move **Y_tilde** to -6. Then move it to -2, and **years of Y_tilde** until inflation is 4 percent.",
        "look": "The sentence above the graph adds up the lost output. What decides its size?",
        "more": "Move **ν** to 0.66, and the years to 1. Which slump is enough?",
        "code": 'pm.phillips_curve(nu=1/3, pi_start=6, years=1).plot("path")',
        "section": "solving",
        "minutes": 4,
        "note": "Give the unit first: one percent of the potential output of one year. Two years at 3 percent below potential lose 6 percent of the output of one year. "
                "The sentence above the graph asks another question until the first slider moves.",
    },
    {
        "title": "Output grows, but slowly",
        "text": "In Islandia, potential output grows by 2 percent a year. This year, output grows by only 1 percent.",
        "predict": "Does unemployment fall, stay the same, or rise? By how many points?",
        "do": "Move the slider **g** from 2 to 1.",
        "look": "Firms sell more than last year. What does this mean for the number of workers that they need?",
        "more": "In another country, potential output grows by only 0.5 percent: move **g_bar** to 0.5, and keep **g** at 1. What happens to unemployment there?",
        "code": 'pm.okun_law().plot("growth")',
        "section": "law",
        "minutes": 3,
        "note": "Hint: potential output grows because workers become more productive and because there are more of them. "
                "The sentence above the graph asks for the growth rate that keeps unemployment constant. It is a good next question for the room.",
    },
    {
        "title": "One shock, two countries",
        "text": "In the spring of 2020, output was 9 percent lower than before the pandemic in the United States, and 11 percent lower in Germany. In the United States, 13 of every 100 jobs were gone.",
        "predict": "How many of every 100 jobs were gone in Germany: 2, 7, or 15?",
        "do": "Run the cell. Read both lines in the second quarter of 2020.",
        "look": "What can a firm do with its workers when there is no work for some months?",
        "more": "Write **\"Canada\"** in the place of Germany. Which country does it look like?",
        "code": 'pm.facts.number_of_jobs(["United States", "Germany"], start="2019 Q4", form="index").plot()',
        "section": "jobs",
        "minutes": 4,
        "note": "Before the pandemic means the last quarter of 2019. The graph counts people with a job in a survey of households, so it can be compared across countries. "
                "The first slide of the class counts jobs in the books of firms, for one month. If students from Germany or Japan are in the room, ask them first.",
    },
    {
        "title": "Two minutes about one slump",
        "text": "Tell the story of the deepest slump of one country, with one graph and one number.",
        "predict": "Take one country, and write what you expect: in which year was output furthest below its trend, and did inflation fall in the years after it?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and what you do not know yet. A slump with rising inflation is a good story too.",
        "open": True,
        "code": ['country = "Indonesia"\npm.business_cycle(country).plot("short run")',
                 'pm.business_cycle(country).table("recessions")',
                 "pm.facts.inflation(country, start=1990).plot()"],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The first graph compares real GDP with its own trend. Some countries also have an official estimate, and the graph shows both. "
                "The inflation graph begins in 1990. For an older slump, students change the year in the last cell. Taiwan has no inflation in these data.",
    },
]
