# The questions of the class on Appendix B. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/appB-accessing-macroeconomic-data-with-python.html"

DECK = {
    "label": "Appendix B",
    "title": "Accessing macroeconomic data with Python",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/appB/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Each cell runs as it is. Then you change one word or one number, and you run it again. "
             "The data come with the library of the book, so the cells need no key and no download from another website.",
    "sections": {
        "B.1": ("A map of macroeconomic data sources", "b.1-a-map-of-macroeconomic-data-sources"),
        "B.1.1": ("Four ways to get data into Python", "b.1.1-four-ways-to-get-data-into-python"),
        "B.1.2": ("Three ideas to keep in mind", "b.1.2-three-ideas-to-keep-in-mind"),
        "B.2": ("Setup", "b.2-setup"),
        "B.3": ("FRED", "b.3-fred"),
        "B.3.1": ("Read the CSV file of a series", "b.3.1-way-4-read-the-csv-file-of-a-series"),
        "B.3.2": ("pandas-datareader", "b.3.2-way-1-pandas-datareader"),
        "B.3.3": ("fredapi, with a free key", "b.3.3-way-1-fredapi-with-a-free-api-key"),
        "B.4": ("World Bank: wbgapi", "b.4-world-bank-wbgapi"),
        "B.4.1": ("A snapshot across all countries", "b.4.1-a-snapshot-across-all-countries"),
        "B.5": ("IMF: imfp", "b.5-imf-imfp"),
        "B.6": ("SDMX: one library for many agencies", "b.6-sdmx-one-library-for-many-agencies-sdmx1"),
        "B.6.1": ("The same code for another agency", "b.6.1-the-same-code-for-another-agency"),
        "B.7": ("Eurostat: the eurostat package", "b.7-eurostat-the-eurostat-package"),
        "B.8": ("DBnomics: one door to many providers", "b.8-dbnomics-one-door-to-many-providers"),
        "B.9": ("Reading data files straight from the web", "b.9-reading-data-files-straight-from-the-web"),
        "B.9.1": ("The Penn World Table", "b.9.1-the-penn-world-table"),
        "B.9.2": ("The Maddison Project Database", "b.9.2-the-maddison-project-database"),
        "B.9.3": ("Our World in Data", "b.9.3-our-world-in-data"),
        "B.9.4": ("This book's own data files", "b.9.4-this-books-own-data-files"),
        "B.10": ("One number, many sources", "b.10-putting-it-together-one-number-many-sources"),
        "B.11": ("Good habits and going further", "b.11-good-habits-and-going-further"),
        "B.11.1": ("Keep a copy and record your sources", "b.11.1-keep-a-copy-and-record-your-sources"),
        "B.11.2": ("When a download fails", "b.11.2-when-a-download-fails"),
        "B.11.3": ("Common errors and how to fix them", "b.11.3-common-errors-and-how-to-fix-them"),
    },
    "sources": [
        "**Questions 1 and 6.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015). The second population of question 1: Maddison Project Database 2023 (Bolt and van Zanden 2024).",
        "**Question 2.** U.S. Bureau of Labor Statistics, through FRED; for other countries, OECD, through FRED.",
        "**Question 3.** The list of countries of pymacro102.",
        "**Question 4.** U.S. Bureau of Labor Statistics, through FRED; U.S. Congressional Budget Office, letter of February 11, 2009.",
        "**Question 5.** Board of Governors of the Federal Reserve System, through FRED.",
        "**Question 7.** FRED, World Bank, International Monetary Fund, Penn World Table 11.0, and Maddison Project Database 2023, downloaded on October 17, 2026.",
        "**Question 8.** Maddison Project Database 2023 (for the United States: U.S. Bureau of Economic Analysis, through FRED); Penn World Table 11.0.",
    ],
}

QUESTIONS = [
    {
        "title": "One country, two population numbers",
        "text": "Zimbabwe in 2022: the Penn World Table has a real GDP of 48,054 million dollars, and a population of 16.069. "
                "The Maddison Project has 15,205 for the same population.",
        "predict": "You divide GDP by 15,205. Does Python print about 2,990, about 3, or an error message?",
        "do": "Run the cell. Then write **15205** in the place of 16.069, and run it again.",
        "look": "What does your result tell you about the unit of each population?",
        "more": "Write both populations in the same unit. By how many people do they differ?",
        "code": "gdp = 48054           # real GDP of Zimbabwe in 2022, in millions of dollars\n"
                "population = 16.069   # the number of the Penn World Table\n"
                "gdp / population",
        "section": "B.1.2",
        "minutes": 3.5,
        "note": "Say nothing about the units of the two populations: students have to find them. A hint for a quiet room: "
                "can a country with a GDP of 48,054 million dollars have 16 people? The cell shows the value of its last line. "
                "After the test, ask: how do you get dollars for each person from the second line?",
    },
    {
        "title": "The highest month, or the year?",
        "text": "In April 2020, unemployment in the United States was 14.8 percent. A table with one number for each year has the average of the twelve months.",
        "predict": "Which number does this table have for 2020: about 14, about 11, or about 8 percent?",
        "do": "Run the cell. Then write **mean** in the place of max, and run it again.",
        "look": "Both numbers are correct. When do you need the highest month, and when the average?",
        "more": "Write **\"Germany\"** as the country. How large is the difference between max and mean there?",
        "code": 'country = "United States"\n'
                "months = pm.facts.unemployment_rate(country, start=2020, end=2021).data[country]\n"
                'months.loc["2020"].max()    # one number for the twelve months of 2020',
        "section": "B.3.1",
        "minutes": 3.5,
        "note": "The table months has one row for each month of 2020 and 2021. The part .loc[\"2020\"] keeps the twelve months of 2020, "
                "and max() takes the largest one. Students change one word.",
    },
    {
        "title": "How many countries match one word?",
        "text": "You want data about Guinea, in West Africa. A program searches the names of all countries, as the library of the World Bank does.",
        "predict": "How many countries have the word Guinea in their name: 1, 2, or 4?",
        "do": "Run the cell: it searches for Korea. Then write **Guinea** in the place of Korea.",
        "look": "Your program takes the first country of the list. What goes wrong, and what is safer than a name?",
        "more": "Search for **Niger**, and then for **Dominica**. Who comes along?",
        "code": 'word = "Korea"\n'
                'countries = pm.data("country list")\n'
                'found = countries["country"].str.contains(word)    # yes or no for each country\n'
                'countries[found][["country", "code"]]',
        "section": "B.4",
        "minutes": 3,
        "note": "The third line asks each name: do you contain this word? The last line keeps the rows with the answer yes. "
                "Let students write the names of the countries that they expect before they run the cell.",
    },
    {
        "title": "A forecast from the year 2009",
        "text": "In February 2009, an office of the U.S. Congress made a forecast. With a new spending program, "
                "unemployment would be 5.4 percent at the end of 2013.",
        "predict": "When did it really fall to 5.4 percent: at the end of 2013, within one year after it, or later?",
        "do": "Run the cell. On the line What happened, find the first month with 5.4 percent.",
        "look": "The forecast is smooth, and the facts are not. Why?",
        "more": "Write **without the program** in the place of with a small effect of the program. Which forecast was closer?",
        "code": 'pm.facts.unemployment_forecasts(end=2016, measure=["what happened",\n'
                '    "forecast with a small effect of the program"]).plot()',
        "section": "B.5",
        "minutes": 3.5,
        "note": "The office is the Congressional Budget Office. Its forecasts are for the fourth quarter of each year. This library has no forecasts of the IMF, so the class uses a forecast "
                "whose end we know. The text above the graph tells the largest miss: ask students to read the graph first. "
                "It also says that a miss of the forecast is no proof about the effect of the program.",
    },
    {
        "title": "Turn the exchange rate around",
        "text": "In July 2008, one euro cost 1.58 dollars, the most since 1999. Another website shows the same data the other way: euros for one dollar.",
        "predict": "There, is July 2008 the highest point, the lowest point, or a point in the middle?",
        "do": "Run the cell. Then delete **1 /** in the third line, and run it again.",
        "look": "A line goes up. What must you know before you say that the euro becomes stronger?",
        "more": "Write **\"Japan\"** in the place of Euro area, with 1 / and without it. When was the yen strongest?",
        "code": 'place = "Euro area"\n'
                'euros = pm.facts.currency_value(place, start=1999).data[place]   # euros for one dollar\n'
                "rate = 1 / euros\n"
                'print("Highest:", rate.idxmax().strftime("%B %Y"), "at", round(rate.max(), 4))\n'
                'print("Lowest: ", rate.idxmin().strftime("%B %Y"), "at", round(rate.min(), 4))',
        "section": "B.6",
        "minutes": 3.5,
        "note": "The library stores euros for one dollar, so 1 / euros is dollars for one euro. The function idxmax gives the month of the highest value. "
                "For Japan, students change the first line. The word euros is then only a name for yen.",
    },
    {
        "title": "South Korea went up. And Japan?",
        "text": "GDP per worker in South Korea was 22 percent of the one in the United States in 1980, and 69 percent in 2023. Japan was at 59 percent in 1980.",
        "predict": "Where was Japan in 2023: at about 85, about 70, or about 55 percent?",
        "do": "Run the cell. Then write **Japan** in the place of South Korea.",
        "look": "Your number compares two countries. What can change it, even when nothing changes in Japan?",
        "more": "Add 1990 and 1996 to the list of years. When was Japan closest to the United States?",
        "code": 'penn = pm.data("accounting")                    # the Penn World Table, one row for each country and year\n'
                'penn["per_worker"] = penn["output"] / penn["workers"]    # output is real GDP\n'
                'wide = penn.pivot(index="year", columns="country", values="per_worker")\n'
                'relative = 100 * wide["South Korea"] / wide["United States"]    # United States = 100\n'
                "relative.loc[[1980, 2023]].round(0)",
        "section": "B.9.1",
        "minutes": 4,
        "note": "These are the steps of the last slides: GDP divided by workers, then divided by the United States of the same year. "
                "The function pivot makes a wide table, with one column for each country. GDP and workers are both in millions, "
                "so the ratio is in dollars for each worker.",
    },
    {
        "title": "Another first year",
        "text": "From 2000 to 2022, growth is 1.28 percent a year in FRED, and 1.11 percent in the Maddison Project: a gap of 0.17 points.",
        "predict": "You start in 2010, and not in 2000. Is the gap smaller, the same, or larger?",
        "do": "Run the cell. Then change the line first = 2000 to **first = 2010**.",
        "look": "The date of the copy, the population, or the prices: which reason fits what you see?",
        "more": "Now take first = 2000 and **last = 2010**. What is the gap in these ten years?",
        "code": "import pandas as pd\n"
                "table = pd.DataFrame({\n"
                '    "FRED": [49915, 54188, 66037], "World Bank": [48616, 52813, 64322], "IMF": [49934, 54207, 66057],\n'
                '    "Penn World Table": [55171, 59466, 71080], "Maddison": [45886, 49267, 58487]}, index=[2000, 2010, 2022])\n'
                "first = 2000\n"
                "last = 2022\n"
                "growth = 100 * ((table.loc[last] / table.loc[first]) ** (1 / (last - first)) - 1)   # percent a year\n"
                "growth.round(2)",
        "section": "B.10",
        "minutes": 4,
        "note": "The numbers are real GDP per person in the United States, from the table of the appendix. "
                "The line growth is the formula of the slide with the five steps. The two ** mean to the power of. "
                "The exponent changes by itself when students change the year.",
    },
    {
        "title": "Two minutes about one country",
        "text": "How fast did income per person grow in one country since 2000? Ask two sources, and tell the class which number you would put in a report.",
        "predict": "Take one country, and write what you expect: do the two sources agree, and by how much can they differ?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph and two numbers. Write the source, the unit, and the years next to each number, and say which one you choose and why.",
        "open": True,
        "code": ['country = "Peru"\npm.facts.income_per_person(country, start=2000).plot()',
                 'maddison = pm.facts.income_per_person(country, start=2000).data[country]\n'
                 'penn = pm.data("countries")\n'
                 'penn = penn[penn["country"] == country].set_index("year")\n'
                 'penn = penn["real_gdp"] / penn["population"]\n'
                 'for name, y in {"Maddison Project": maddison, "Penn World Table": penn}.items():\n'
                 '    print(name, round(100 * ((y[2022] / y[2000]) ** (1 / 22) - 1), 2), "percent a year")',
                 "pm.facts.income_per_person(country).sources()"],
        "section": "B.10",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "It works for 161 countries. The class has already seen the United States. In this library, its numbers come from FRED and not from the Maddison Project, "
                "so ask for another country. The two sources agree for Bolivia and Japan, and they are far apart for China and Ireland.",
    },
]
