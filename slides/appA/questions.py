# The questions of the class on Appendix A. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/appA-google-colab-and-ai-powered-python.html"

DECK = {
    "label": "Appendix A",
    "title": "Google Colab and AI-powered Python",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/appA/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "In this class you change one number or one word in a cell, and you run it again. If something breaks, "
             "choose **Runtime** and then **Run all**. Islandia is the imaginary country of the book.",
    "sections": {
        "A.1": ("What is Google Colab?", "a.1-what-is-google-colab"),
        "A.2": ("A guided tour of Colab", "a.2-a-guided-tour-of-colab"),
        "A.3": ("Working in a notebook", "a.3-working-in-a-notebook"),
        "A.3.1": ("The order of cells matters", "a.3.1-the-order-of-cells-matters"),
        "A.3.2": ("Useful keyboard shortcuts", "a.3.2-useful-keyboard-shortcuts"),
        "A.3.3": ("Getting help", "a.3.3-getting-help"),
        "A.4.1": ("Numbers and arithmetic", "a.4.1-numbers-and-arithmetic"),
        "A.4.2": ("Variables", "a.4.2-variables"),
        "A.4.3": ("Types of values and f-strings", "a.4.3-types-of-values-and-f-strings"),
        "A.4.4": ("Lists and loops", "a.4.4-lists-and-loops"),
        "A.4.5": ("Making decisions with if", "a.4.5-making-decisions-with-if"),
        "A.4.6": ("Dictionaries", "a.4.6-dictionaries"),
        "A.4.7": ("Functions", "a.4.7-functions"),
        "A.4.8": ("Libraries and errors", "a.4.8-libraries-and-errors"),
        "A.5": ("AI-powered coding in Colab", "a.5-ai-powered-coding-in-colab"),
        "A.5.1": ("Why you still need to read Python", "a.5.1-why-you-still-need-to-read-python"),
        "A.5.2": ("Asking Gemini", "a.5.2-asking-gemini"),
        "A.5.3": ("Generating code", "a.5.3-generating-code"),
        "A.5.4": ("Explain error", "a.5.4-explain-error"),
        "A.5.5": ("The agent", "a.5.5-the-agent-a-whole-analysis-from-one-request"),
        "A.5.6": ("Learn Mode", "a.5.6-learn-mode-gemini-as-a-tutor"),
        "A.5.7": ("Writing good prompts", "a.5.7-writing-good-prompts"),
        "A.5.8": ("Checking AI output", "a.5.8-checking-ai-output"),
        "A.5.9": ("Using AI responsibly", "a.5.9-using-ai-responsibly"),
        "A.6": ("The data science libraries of this book", "a.6-the-data-science-libraries-of-this-book"),
        "A.6.1": ("The setup cell", "a.6.1-the-setup-cell"),
        "A.6.2": ("NumPy: math on whole arrays", "a.6.2-numpy-math-on-whole-arrays"),
        "A.6.3": ("pandas: data tables", "a.6.3-pandas-data-tables"),
        "A.6.4": ("Plotly Express: charts from data tables", "a.6.4-plotly-express-charts-from-data-tables"),
        "A.6.5": ("Plotly graph objects", "a.6.5-plotly-graph-objects-charts-built-piece-by-piece"),
        "A.6.6": ("ipywidgets: sliders and menus", "a.6.6-ipywidgets-sliders-and-menus"),
        "A.7": ("Which economies grew fastest after 1990?", "a.7-putting-it-together-which-economies-grew-fastest-after-1990"),
        "A.8": ("Going further", "a.8-going-further"),
        "A.8.1": ("Common errors and how to fix them", "a.8.1-common-errors-and-how-to-fix-them"),
        "A.8.2": ("Where to learn more", "a.8.2-where-to-learn-more"),
        "A.9": ("Concluding remarks", "a.9-concluding-remarks"),
    },
    "sources": [
        "**Questions 1, 3, and 4.** Small examples with numbers that we made up. The model of question 3 is the Solow model of Chapter 5.",
        "**Questions 2, 5, 6, 7, and 8.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015), real GDP per person from the output side, in dollars of 2021. "
        "The regions of question 5 are the ones of the World Bank.",
    ],
}

QUESTIONS = [
    {
        "title": "The same cell, three times",
        "text": "The first cell stores an income of 100. The second cell raises this income by 10 percent, and prints it. In Python, a star means \"times\".",
        "predict": "You run the first cell once, and the second cell three times. What is the last number: 110, 130, or 133.1?",
        "do": "Do it. Look at the number in brackets beside the cell each time.",
        "look": "The words in the second cell never change. What decides its result?",
        "more": "Run the first cell again, and then the second one. Which number do you expect?",
        "code": ["income = 100", "income = income * 1.1\nprint(round(income, 1))"],
        "section": "A.3.1",
        "minutes": 3,
        "note": "The first task is also a test that everybody can run a cell. Walk around, and help with Shift+Enter. "
                "In Python, the star multiplies, and round(income, 1) keeps one decimal. "
                "The line income = income * 1.1 looks wrong to a student of mathematics: take the current income, multiply it, and store the result under the same name.",
    },
    {
        "title": "From the formula to Python",
        "text": "Income per person in Peru rose from 4,134 dollars in 1990 to 14,338 in 2023. "
                "The cell should give the average growth rate of these 33 years. It has a mistake.",
        "predict": "What do you get: an error message, a number that looks right, or one that cannot be true?",
        "do": "Run the cell. Then correct the line that starts with **g**.",
        "look": "What did Python compute first? How can you check such a number in your head?",
        "more": "Bolivia went from 2,503 to 9,640 dollars. Did it grow faster than Peru?",
        "code": 'y_1990, y_2023 = 4134, 14338\ng = (y_2023 / y_1990) ** 1 / 33 - 1\nprint(f"growth: {g:.1%} a year")',
        "section": "A.4.2",
        "minutes": 3.5,
        "note": "Students need the formula of the last slide, so leave it on the board. The two stars are the power. "
                "The print line writes g as a percentage with one decimal: they do not have to change it. "
                "Hint for a quiet room: multiplication comes before addition, and what comes before a division?",
    },
    {
        "title": "Islandia invests twice as much",
        "text": "Islandia invests 20 percent of its output each year, and 10 percent of its capital wears out. The loop runs this model for 100 years.",
        "predict": "Islandia now invests 40 percent. Is its capital in the end less than double, double, or almost three times as large?",
        "do": "Run the cell. Then write **0.4** in the place of 0.2, and run it again.",
        "look": "Divide the second result by the first one. What happens with the extra output?",
        "more": "Write **k = 10** in the place of k = 1. Where does capital end now?",
        "code": "s, d = 0.2, 0.1\nk = 1\nfor year in range(100):\n    k = k + s * k ** (1 / 3) - d * k\nprint(round(k, 2))",
        "section": "A.4.4",
        "minutes": 4,
        "note": "Introduce Islandia: the imaginary country of the book. Read the loop aloud once: the line with four spaces runs 100 times, and the print runs once. "
                "Students who write 40 in the place of 0.4 get a very large number. Let them find out why.",
    },
    {
        "title": "Ask an assistant for the average growth rate",
        "text": "Income rises from 100 to 150, and then it falls to 75: +50 and -50 percent. "
                "An assistant says: \"The average growth is 0 percent a year.\"",
        "predict": "Which constant rate brings 100 to 75 in two years: 0, about -13, or -25 percent a year?",
        "do": "Run both cells: the code of the assistant, and our formula.",
        "look": "Both run without an error. Which one do you trust? Check it by hand.",
        "more": "Write **150** in the place of 75, and **0** in the place of -50. Do the two agree now?",
        "code": ['incomes = [100, 150, 75]\nrates = [50, -50]\nprint("average of the rates:", sum(rates) / len(rates), "percent")',
                 'g = (incomes[2] / incomes[0]) ** (1 / 2) - 1\nprint(f"our formula: {g:.1%}")'],
        "section": "A.5.1",
        "minutes": 3.5,
        "note": "A list counts from 0, so incomes[0] is the first income, and incomes[2] is the last one. "
                "The words of the assistant are our own example, and not a real answer. "
                "For the check by hand: begin with 100, and multiply two times by one plus the rate. "
                "In the extra line, students change the first cell and run both cells again.",
    },
    {
        "title": "Two regions in 1970",
        "text": "In 2023, income in the country in the middle was 26,712 dollars in East Asia and Pacific, and 19,364 in Latin America.",
        "predict": "And in 1970: was East Asia already richer, were the two equal, or was Latin America richer?",
        "do": "Run the cell. Then write **1970** in the place of 2023, and run it again.",
        "look": "Divide the income of 2023 by the one of 1970, for both regions. What can this comparison of countries hide?",
        "more": "Compare Sub-Saharan Africa and South Asia in 1970. Then try **1980** and **1990**. When did South Asia pass?",
        "code": 'table = pm.data("growth").merge(pm.data("groups"), on="country")   # incomes and regions\n'
                'one_year = table[table["year"] == 2023]                            # keep one year\n'
                '# the income of the country in the middle, for each region\n'
                'one_year.groupby("region")["gdp_per_person"].median().sort_values()',
        "section": "A.6.3",
        "minutes": 4,
        "note": "The country in the middle is the median: half of the countries are richer, and half are poorer. "
                "The first line of the cell joins the table of incomes with the table of the regions. The second line keeps one year. "
                "The third line makes one group for each region. Dollars have the value of 2021, and they buy the same everywhere.",
    },
    {
        "title": "When did Japan grow fastest?",
        "text": "The cell draws income per person in Japan and the United States on a normal scale: each step on the axis adds the same number of dollars.",
        "predict": "When was the growth rate of Japan highest: 1950 to 1970, 1970 to 1990, or after 1990?",
        "do": "Run the cell. Then write **True** in the place of False: now each step multiplies by the same number.",
        "look": "When is the line of Japan steepest in the first graph, and in the second one? Why?",
        "more": "Add **\"South Korea\"** to the list. When did its fast growth begin?",
        "code": 'import plotly.express as px\ntable = pm.data("growth")\n'
                'two = table[table["country"].isin(["Japan", "United States"])]\n'
                'px.line(two, x="year", y="gdp_per_person", color="country", log_y=False)',
        "section": "A.6.4",
        "minutes": 3.5,
        "note": "The name log_y stands for a logarithmic axis, which this book calls a ratio scale. False and True need a capital letter. "
                "Students can move the mouse over a line to read a year. Ask them to compare dollars first, and percent later.",
    },
    {
        "title": "Start the clock in 2000",
        "text": "From 1990 to 2023, income per person in China grew by 7.6 percent a year. This was one of the three fastest rates in the world.",
        "predict": "Now count from 2000 to 2023. Is China first, among the first five, or not even among the first ten?",
        "do": "Run the cell: it lists the ten fastest. Then write **2010** in the place of 2000.",
        "look": "Look for China, and read the names at the top. Why can the first year change the list?",
        "more": "Write **2005**. Which surprise do you see, and do you believe it?",
        "code": 'table = pm.data("growth")\n'
                'wide = table.pivot(index="country", columns="year", values="gdp_per_person")\n'
                'start, end = 2000, 2023     # the first and the last year\n'
                'growth = ((wide[end] / wide[start]) ** (1 / (end - start)) - 1) * 100\n'
                'growth.nlargest(10).round(1)     # the ten largest numbers, in percent a year',
        "section": "A.7",
        "minutes": 4,
        "note": "The second line makes a wide table: one row for each country, and one column for each year. The fourth line is our formula, for all countries at once. "
                "Write **15** in the place of 10 to see the place of China. "
                "If a student writes 1990: Bosnia and Herzegovina is first here, and Guyana is first in the appendix. The library measures GDP in a slightly different way.",
    },
    {
        "title": "Two minutes about one country",
        "text": "Did one country really grow since 1990? Tell its story with one graph and one number, and say how you checked the number.",
        "predict": "Take one country, and write what you expect: is its income today half, double, or four times the income of 1990?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep the graph. Write the fact, the number, and one check that shows that the number is right.",
        "open": True,
        "code": ['country = "Peru"\nimport plotly.express as px\ntable = pm.data("growth")\n'
                 'y = table[table["country"] == country].set_index("year")["gdp_per_person"].loc[1990:]',
                 'rates = y.pct_change() * 100     # the growth rate of each year\ng = ((y[2023] / y[1990]) ** (1 / 33) - 1) * 100\n'
                 'print(country, "from", y[1990], "to", y[2023], "dollars")\n'
                 'print("average of the yearly rates:", round(rates.mean(), 1))\nprint("our formula:", round(g, 1))',
                 'px.line(table[table["country"].isin([country, "United States"])],\n'
                 '        x="year", y="gdp_per_person", color="country", log_y=True)'],
        "section": "A.9",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "They may ask Gemini for help, and then they say what they checked. "
                "The names are the ones of pm.data(\"country list\"). Curaçao, Sint Maarten, and South Sudan have no number for 1990. "
                "If a student takes Venezuela, ask whether the number can be true: slide \"Look at your data before you trust it\".",
    },
]
