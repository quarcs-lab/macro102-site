# The questions of the class on Chapter 16. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch16-consumption.html"

DECK = {
    "label": "Chapter 16",
    "title": "Consumption",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch16/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book. Irving is a student there. He earns 1 today and 5 in the future, "
             "and one unit is 10,000 dollars. His life has two periods, today and the future, and each one lasts many years.",
    # the sections of the data have no numbers, so all the keys are words
    "sections": {
        "overview": ("Model overview", "model-overview"),
        "assume": ("The two-period consumption model", "the-two-period-consumption-model"),
        "solve": ("Solving the two-period model", "solving-the-model"),
        "predict": ("What the two-period model predicts", "what-the-model-predicts"),
        "utility": ("Flow utility", "fig.-1-flow-utility"),
        "smooth": ("The desire to smooth consumption", "fig.-2-the-desire-to-smooth-consumption"),
        "permanent": ("Permanent income and the life cycle", "permanent-income-and-the-life-cycle"),
        "limits": ("Taxes, borrowing constraints and uncertainty", "taxes-borrowing-constraints-and-uncertainty"),
        "extra": ("The marginal propensity to consume", "key-numbers-the-marginal-propensity-to-consume"),
        "debt": ("Household debt in the United States", "fig.-3-household-debt-as-a-percentage-of-gdp"),
        "debtworld": ("Household debt in 43 countries", "beyond-the-united-states-household-debt-in-43-countries"),
        "saving": ("The personal saving rate", "fig.-4-the-personal-saving-rate"),
        "savingworld": ("Household saving in 35 countries", "beyond-the-united-states-household-saving-in-35-countries"),
        "wealth": ("Household wealth in the United States", "fig.-5-household-wealth-as-a-ratio-to-income"),
        "both": ("Wealth and saving together", "wealth-and-saving-together"),
        "wealthworld": ("Household wealth in 26 countries", "beyond-the-united-states-household-wealth-in-26-countries"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 1, 2, 3, and 5.** The model of Chapter 16 with the numbers of Irving, who lives in Islandia, an imaginary country.",
        "**Question 4.** U.S. Bureau of Economic Analysis, through FRED: real income after taxes and real consumption of households.",
        "**Question 6.** OECD Data Explorer, national accounts (saving) and harmonised unemployment rates, through FRED.",
        "**Question 7.** OECD Data Explorer, national accounts (saving); Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015), growth of real GDP per person.",
        "**Question 8.** Bank for International Settlements (debt); OECD Data Explorer, national accounts (saving). "
        "Each graph names its own sources.",
    ],
}

QUESTIONS = [
    {
        "title": "The same wages at a higher interest rate",
        "text": "Irving, a student in Islandia, earns 1 today and 5 in the future. The interest rate for the whole period rises from 0 to 50 percent.",
        "predict": "Does his total wealth stay at 6, fall to about 4.3, or rise to 8.5?",
        "do": "Move the slider **R** from 0 to 0.5. Read his total wealth above the graph.",
        "look": "No wage has changed. Why does his wealth move, or why not?",
        "more": "His neighbor has money and no future wages. Move **y_future** to 0, **f_today** to 4, and then **R** again. What is different?",
        "code": "pm.consumption(R=0).plot()",
        "section": "assume",
        "minutes": 3,
        "note": "One period lasts many years, so 50 percent for the whole period is not extreme. Over ten years it is about 4 percent a year. "
                "The graph also shows what Irving consumes. Ask students to look only at total wealth for now.",
    },
    {
        "title": "Good news about the future",
        "text": "Irving earns 1 today. He learns that he will earn 7 in the future, and not 5. The interest rate is 0.",
        "predict": "Does he consume more today: nothing more, 1 more, or 2 more?",
        "do": "Move the slider **y_future** from 5 to 7.",
        "look": "The money arrives later, and he earns the same today. Why does he not wait? Who pays for his consumption today?",
        "more": "The news comes together with a bad year: move **y_today** from 1 to 0.5 too. Does he now consume more or less than before the news?",
        "code": "pm.consumption(R=0).plot()",
        "section": "smooth",
        "minutes": 3,
        "note": "Hint for a quiet room: with an interest rate of 0 and equal weights, Irving wants the same amount in both periods. "
                "Two more units have to be shared.",
    },
    {
        "title": "Irving becomes impatient",
        "text": "The interest rate for the whole period is 25 percent. Irving was patient, with beta = 1. Now the future counts 20 percent less for him: beta = 0.8.",
        "predict": "Does his consumption now rise, stay the same, or fall from today to the future?",
        "do": "Move the slider **beta** from 1 to 0.8. Compare consumption today with consumption in the future.",
        "look": "Which force pulls consumption into the future, and which one pulls it to today? How strong is each one?",
        "more": "Move **beta** to 0.6. Then find an **R** that makes consumption equal in both periods again.",
        "code": "pm.consumption(R=0.25).plot()",
        "section": "solve",
        "minutes": 3,
        "note": "The slide before has the Euler equation in its general form. Students who are fast can put 1/c into it and find the answer without the graph.",
    },
    {
        "title": "One month with much more income",
        "text": "In March 2021, the real income of households in the United States rose by 23 percent in one month. One month later, most of the rise was gone.",
        "predict": "Of each additional dollar of income, how much did they spend in the same month: about 15, 50, or 90 cents?",
        "do": "Run the cell. Compare February with March 2021 on both lines.",
        "look": "Does this fit a household that plans for its whole life? Where did the rest of the money go?",
        "more": "Income rose in April 2020 too. Why did consumption fall?",
        "code": "pm.facts.household_income_and_consumption(\"United States\", start=2019, end=2022).plot()",
        "section": "permanent",
        "minutes": 4,
        "note": "Income is counted after taxes and with the transfers of the government, which were large in the pandemic. That is why it can jump for one month. "
                "Each month counts at a yearly rate, so students compare the two jumps and not the levels. "
                "Let them divide: the rise of consumption over the rise of income.",
    },
    {
        "title": "A tax cut that comes back",
        "text": "The government gives Irving 1 today and takes 1 back in the future. The interest rate is 0, and no bank gives him a loan.",
        "predict": "Does his consumption today rise by 0, 0.5, or 1? Over his whole life, is he better off or worse off?",
        "do": "Move **y_today** from 1 to 2, and then **y_future** from 5 to 4.",
        "look": "His total wealth is the same as before. What did the government really give him?",
        "more": "Now a bank lends to him: move **b_max** to 2. What does the tax cut change?",
        "code": "pm.consumption(R=0, b_max=0).plot()",
        "section": "limits",
        "minutes": 4,
        "note": "The slider b_max is the largest loan that he can get. At 0 he can get none. "
                "Utility answers the second part of the prediction: compare consumption of 1 and 5 with 2 and 4.",
    },
    {
        "title": "A crisis comes to Ireland",
        "text": "In 2007, households in Ireland saved less than 1 percent of their income. Two years later, unemployment was at 10 percent, twice as high as before.",
        "predict": "How much did they save in 2009: nothing, about 4 percent, or more than 10 percent?",
        "do": "Run the cell. Point at 2007 and at 2009, first for Ireland and then for Germany.",
        "look": "Many people lost their jobs. Why does saving move this way, and why is Germany different?",
        "more": "Write **\"Greece\"** in the place of **\"Germany\"**. What happened there after 2009, and how can households live like that?",
        "code": 'pm.facts.household_saving_rate(["Ireland", "Germany"], start=2000).plot()',
        "section": "savingworld",
        "minutes": 3,
        "note": "People who lose their job save less. Ask what the others do, who still have a job and are afraid. "
                "The saving rate here is net, in percent of income after taxes.",
    },
    {
        "title": "Fast growth and saving in China",
        "text": "From 2000 to 2022, income in China grew by about 8 percent a year. In the graph, each point is a country, and the line is the model.",
        "predict": "Does the model say that such a household saves or borrows? Can more patience change this?",
        "do": "Run the cell. Read what the model says about China, above the graph. Then move **beta** from 1 to 1.5, a very patient household.",
        "look": "What do households in China really do? Why could they save, if they expect to be richer?",
        "more": "Write **\"South Korea\"** in the place of **\"China\"**. Is the model closer to the data there?",
        "code": 'pm.consumption(country="China").plot("data")',
        "section": "savingworld",
        "minutes": 4,
        "note": "The line falls: a household that will be richer has less reason to save today. It leaves the graph at the bottom before it reaches China, so the text gives the number. "
                "With beta above 1, the future counts more than today. Ask what the second act said about risk and about loans.",
    },
    {
        "title": "Two minutes about the households of one country",
        "text": "Tell the story of the households of one country, with one graph and one number.",
        "predict": "Take one country, and write what you expect: did its households borrow more since 2000, and do they save more or less than the model says?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Mexico"\npm.facts.household_debt(country, start=2000).plot()',
                 "pm.facts.household_saving_rate(country, start=2000).plot()",
                 "pm.consumption(country=country).plot()"],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "Some countries, such as Bolivia, have no numbers for households alone. The title and the text of the graph then say what it shows. "
                "In the last graph each period has ten years, with the growth of the country.",
    },
]
