# The questions of the class on Chapter 3. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch03-an-overview-of-long-run-economic-growth.html"

DECK = {
    "label": "Chapter 3",
    "title": "An overview of long-run economic growth",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch03/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Income per person means GDP per person: what an economy produces in a year, divided by its people. "
             "Most questions use real countries. Islandia is the imaginary country of the book.",
    # the sections of a chapter are named by words
    "sections": {
        "rule": ("Growth rates and the constant growth rule", "growth-rates-and-the-constant-growth-rule"),
        "logs": ("The ratio scale and the Rule of 70", "logarithms-the-ratio-scale-and-the-rule-of-70"),
        "average": ("The average annual growth rate", "the-average-annual-growth-rate"),
        "rules": ("Growth rates of products, ratios and powers", "growth-rates-of-products-ratios-and-powers"),
        "longrun": ("Growth over the very long run", "fig.-1-economic-growth-over-the-very-long-run"),
        "divergence": ("The Great Divergence", "key-numbers-the-great-divergence"),
        "usa": ("GDP per person in the United States", "fig.-2-per-capita-gdp-in-the-united-states"),
        "population": ("Population over time", "fig.-3-population-over-time"),
        "ratio": ("Population over time, revisited", "fig.-4-population-over-time-revisited"),
        "usaratio": ("The United States on a ratio scale", "fig.-5-u.s.-per-capita-gdp-on-a-ratio-scale"),
        "since1870": ("GDP per person since 1870", "fig.-6-per-capita-gdp-since-1870"),
        "spurts": ("Growth spurts and relative incomes", "key-numbers-growth-spurts-and-relative-incomes"),
        "levels": ("Levels and growth rates across countries", "fig.-7-levels-and-growth-rates-of-per-capita-gdp"),
        "people": ("The population of the world by income", "fig.-8-the-worlds-population-by-per-capita-gdp"),
        "poverty": ("Fewer people in poverty", "key-numbers-fewer-people-in-poverty"),
        "gdp": ("Population, GDP and GDP per person", "fig.-9-u.s.-population-gdp-and-per-capita-gdp"),
        "table": ("Examples of growth-rate calculations", "table-3.1-examples-of-growth-rate-calculations"),
        "end": ("Concluding remarks", "concluding-remarks"),
        "problems": ("Practice problems", "practice-problems"),
    },
    "sources": [
        "**Questions 1, 5, 6, and 8.** Maddison Project Database 2023 (Bolt and van Zanden 2024), and for the earliest years the Maddison Database 2010.",
        "**Question 2.** U.S. Bureau of Economic Analysis, through FRED, and the Maddison Project Database 2023 before 1929.",
        "**Questions 3 and 4.** The constant growth rule of Chapter 3 with the numbers of Islandia, an imaginary country.",
        "**Question 7.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015).",
        "**Question 8, the second graph.** The library says where each number comes from: `pm.growth(country=country).sources()`.",
    ],
}

QUESTIONS = [
    {
        "title": "The United Kingdom and China since the year 1",
        "text": "In the year 1000, income per person was about the same in both countries: "
                "1,500 dollars a year, in prices of 2022.",
        "predict": "How many times richer was the United Kingdom in 1700, and in 1870? "
                   "Choose for each year: 1.6, 3, or 6 times.",
        "do": "Run the cell. Point at 1700 and at 1870, and divide the two numbers.",
        "look": "Which country changed more between 1700 and 1870? What could be the reason?",
        "more": "Point at 2022. How large is the gap now, and what happened in China?",
        "code": 'pm.facts.income_per_person(["United Kingdom", "China"], start=1).plot()',
        "section": "longrun",
        "minutes": 4,
        "note": "Ask students to draw the two lines on paper before they run the cell. Most of them draw a slow and steady rise from the year 1. "
                "The numbers before 1800 are rough estimates for a few years far apart, so the shape matters more than each number.",
    },
    {
        "title": "More dollars each year in the United States",
        "text": "From 1870 to 1970, income per person in the United States rose by 26,000 dollars. "
                "From 1970 to 2022, it rose by 47,000 dollars, in half the time.",
        "predict": "In percent a year, was growth faster in the second period, slower, or about the same? Write two numbers.",
        "do": "Run the cell, and compare the two bars.",
        "look": "How can dollars and percentages tell different stories? What does a percentage compare?",
        "more": "Write 2000 in the place of 1970, two times. What changed after 2000?",
        "code": 'pm.facts.income_per_person("United States", year=[(1870, 1970), (1970, 2022)], form="growth").plot()',
        "section": "usa",
        "minutes": 3,
        "note": "Each bar is the average growth rate of a period, in percent a year. The text above the graph ends with a general question about rich and poor countries. "
                "It does not belong to this graph, so tell students to go past it.",
    },
    {
        "title": "Two percent in the place of one",
        "text": "Income per person in Islandia is 6 thousand dollars. With growth of 1 percent a year, it is 16.2 thousand after 100 years.",
        "predict": "Growth is 2 percent a year from the start. Is income after 100 years about 26, 32, or 43 thousand dollars?",
        "do": "Move the slider **g** from 0.01 to 0.02.",
        "look": "The dotted line shows growth without compounding: the same dollars every year. Why does the solid line move away from it?",
        "more": "Turn on the ratio scale. Which shape does the solid line have now, and why?",
        "code": "pm.growth(g=0.01).plot()",
        "section": "population",
        "minutes": 4,
        "note": "The three numbers have a meaning. 26 is twice the gain of 10.2 thousand, and 32 is twice the final income. "
                "Ask who chose which one, and why, before anybody moves the slider.",
    },
    {
        "title": "Twice the growth",
        "text": "An economy that grows by 3.5 percent a year doubles its income in 20 years. Another one grows by 7 percent.",
        "predict": "How many years does the second economy need to double its income: 5, 10, or 14?",
        "do": "Move the slider **g** from 0.035 to 0.07.",
        "look": "For both economies, multiply the growth rate in percent by the years. What do you find? Say it as a rule.",
        "more": "Move **g** to 0.02. How many times does income double in a century?",
        "code": 'pm.growth(g=0.035).plot("doubling time")',
        "section": "logs",
        "minutes": 3,
        "note": "The horizontal axis shows the growth rate, not time. Say this before students start. "
                "Let them find the rule themselves. The next slide derives it.",
    },
    {
        "title": "Niger: eight times as much output",
        "text": "Niger, in West Africa, produced almost eight times as much in 2022 as in 1950.",
        "predict": "What happened to GDP per person in the same years: almost no change, three times as much, or eight times as much?",
        "do": "Run the cell. All three lines start at 100. Point at 2022.",
        "look": "Where did the extra output go? Find a rule that connects the growth of the three lines.",
        "more": "Write **\"Japan\"**, and 2010 in the place of 1950. Which line grows faster now: GDP, or GDP per person?",
        "code": 'pm.facts.output_and_population("Niger", start=1950).plot()',
        "section": "gdp",
        "minutes": 4,
        "note": "A hint for a quiet room: GDP is GDP per person times the number of people. If one of the two factors does not change, "
                "what must the other one do?",
    },
    {
        "title": "Ghana and South Korea in 1960",
        "text": "In 1960, income per person was 2,835 dollars in Ghana, and 1,997 dollars in South Korea.",
        "predict": "Which country was richer in 2022, and how many times richer: 3, 10, or 25 times?",
        "do": "Run the cell, and compare the ends of the two lines.",
        "look": "Income also rose in Ghana. How often did it double in each country? Use this to explain the gap.",
        "more": "Write **\"Botswana\"** in the place of Ghana. It had 728 dollars in 1960. Did it fall behind too?",
        "code": 'pm.facts.income_per_person(["Ghana", "South Korea"], start=1960).plot()',
        "section": "since1870",
        "minutes": 4,
        "note": "Most students know that South Korea is rich today. Few know that Ghana was ahead in 1960. "
                "Let one student say what a visitor would have expected in that year.",
    },
    {
        "title": "Count people, not countries",
        "text": "In 1960, about 7 of 10 people lived in countries with an income per person below 5,000 dollars a year. In 2019, only 1 of 10.",
        "predict": "Where was this share in 1990: at 7, 4, or 2 of 10?",
        "do": "Run the cell. Find 5,000 dollars on the horizontal axis, and compare the three lines.",
        "look": "The marked country is China. How does it explain when the share changed? What does the graph not tell us about poor people?",
        "more": "Write 2000 in the place of 1990. Where was China in that year?",
        "code": 'pm.facts.population_by_income("China", year=[1960, 1990, 2019]).plot()',
        "section": "people",
        "minutes": 4,
        "note": "Explain the axes first. Countries stand in a row from the poorest to the richest, and each one adds its people. "
                "The height of the line at 5,000 dollars is the share of people in countries below that income. The dollars have the prices of 2021. The mind map of the title slide shows how low the share was in 2019, so the question is about the year between.",
    },
    {
        "title": "Two minutes about one country",
        "text": "Tell the story of the growth of one country, with one graph and one number.",
        "predict": "Take one country, and write what you expect: since 1990, did its income per person grow faster or slower than 2 percent a year?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Compute how many years its income needs to double. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Peru"\npm.facts.income_per_person(country, start=1950).plot()',
                 'pm.growth(country=country, start=1990).plot("data")',
                 "pm.facts.output_and_population(country, start=1950).plot()"],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The first and the second graph have dollars of different sources and years, so students compare growth, and not levels. "
                "A country whose income fell has no doubling time: this student can say how many years it takes to halve. Venezuela does not work in the second graph, because its prices are not reliable. The message in the notebook says so.",
    },
]
