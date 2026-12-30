# The questions of the class on Chapter 18. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch18-the-government-and-the-macroeconomy.html"

DECK = {
    "label": "Chapter 18",
    "title": "The government and the macroeconomy",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch18/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book, and Mainland is its neighbor. The debt of a government is in percent "
             "of GDP. A deficit means that the government spends more than it collects, and a surplus is the opposite.",
    # the sections of the data have no numbers, so the keys are words
    "sections": {
        "budget": ("Revenue and spending of the U.S. government", "fig.-1-u.s.-federal-government-revenue-and-spending"),
        "table": ("The federal budget in one table", "table-18.1-the-federal-budget-in-2023-and-2025"),
        "debt": ("Debt and deficits in the United States", "fig.-2-federal-debt-and-deficits-in-the-united-states"),
        "growth": ("Primary deficits and growth", "key-numbers-primary-deficits-and-growth"),
        "centuries": ("Two centuries of government debt", "beyond-the-united-states-two-centuries-of-government-debt"),
        "size": ("Government spending around the world", "fig.-3-government-spending-around-the-world-2019"),
        "net": ("Debt around the world", "fig.-4-debt-gdp-ratios-around-the-world"),
        "flow": ("The flow budget constraint", "the-flow-budget-constraint"),
        "present": ("The intertemporal budget constraint", "the-intertemporal-budget-constraint"),
        "ratio": ("The debt-GDP ratio and sustainability", "the-debt-gdp-ratio-and-sustainability"),
        "saving": ("Saving, investment, and crowding out", "saving-investment-and-crowding-out"),
        "invest": ("Investment and the budget deficit", "fig.-5-u.s.-private-investment-and-the-budget-deficit"),
        "future": ("Spending and revenue until 2056", "fig.-6-u.s.-federal-spending-and-revenues-19502075"),
        "path": ("What the projection means for the debt", "what-the-projection-means-for-the-debt"),
        "parts": ("Pensions, health, and all other spending", "fig.-7-components-of-federal-spending-19502075"),
        "rising": ("The arithmetic of rising health spending", "the-arithmetic-of-rising-health-spending"),
        "health": ("Health spending in rich countries", "key-numbers-why-health-spending-rises"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 1 and 7.** Office of Management and Budget, Historical Tables; Congressional Budget Office, The Long-Term Budget Outlook, February 2026.",
        "**Question 2.** OECD, Government at a Glance, all levels of government.",
        "**Questions 3 and 5.** The models of Chapter 18 with the numbers of Islandia, an imaginary country.",
        "**Questions 4 and 6.** The model of the debt with rounded numbers of the United States (Office of Management and Budget; Congressional Budget Office).",
        "**Question 8.** International Monetary Fund, World Economic Outlook, and the sources that `pm.government_debt(country=country).sources()` prints.",
    ],
}

QUESTIONS = [
    {
        "title": "The debt after the war",
        "text": "In 1946, the United States had a debt of 106 percent of GDP. In 1974 it was 23 percent. "
                "These are 29 budgets, from 1946 to 1974.",
        "predict": "How many of the 29 budgets had a surplus: about 8, about 16, or about 24?",
        "do": "Run the cell. Count the years in which the budget balance is above zero.",
        "look": "What else can make a debt smaller in percent of GDP?",
        "more": "Write 1975 and 2007 in the place of the two years. When did the debt fall this time?",
        "code": 'pm.facts.debt_and_budget_balance("United States", start=1946, end=1974).plot()',
        "section": "debt",
        "minutes": 4,
        "note": "Point at a year to read its number. The budget balance is revenue minus spending, so above zero is a surplus. "
                "One surplus, in 1960, is so small that students may miss it. Seven or eight is a good count. "
                "The sentence above the graph says that GDP grows too. Ask for the next step: did the government owe fewer dollars in 1974?",
    },
    {
        "title": "Six governments",
        "text": "Compare what six governments spend, in percent of GDP: France, Japan, South Korea, Sweden, the United Kingdom, and the United States. "
                "All levels of government count, also states and cities.",
        "predict": "Put the six in order for 2024. Is the United States second, fourth, or sixth?",
        "do": "Run the cell. Then write 2007 in the place of 2024, and run it again.",
        "look": "In which country did the government grow most in these 17 years? What could be the reason?",
        "more": "Write 2020 as the year. Why are all six numbers so high?",
        "code": 'countries = ["France", "Japan", "South Korea", "Sweden", "United Kingdom", "United States"]\n'
                "pm.facts.government_spending(countries, year=2024).plot()",
        "section": "size",
        "minutes": 4,
        "note": "Let students write the whole order before they run the cell. Ask one student why the size in dollars would be a bad measure here.",
    },
    {
        "title": "Everything is paid, except the interest",
        "text": "Islandia has a debt of 100 percent of its GDP. Taxes pay for all public spending, but not for the interest. "
                "The interest rate is 4 percent, and GDP grows by 4 percent a year.",
        "predict": "The interest rate rises to 6 percent for good. After 60 years, is the debt 100, 220, or more than 300 percent of GDP?",
        "do": "Move the slider **i** from 0.04 to 0.06.",
        "look": "Taxes pay for all spending. So what moves the debt from one year to the next?",
        "more": "Move **g** to 0.08. What happens now?",
        "code": "pm.government_debt(b0=100, i=0.04, g=0.04, d=0).plot()",
        "section": "ratio",
        "minutes": 4,
        "note": "Islandia is the imaginary country of the book. Both numbers, the interest rate and the growth of GDP, include inflation. "
                "Let students run the cell first: with 4 and 4 percent the line is flat.",
    },
    {
        "title": "Ten years without a payment",
        "text": "In 1950, the U.S. debt was 78.6 percent of GDP. Interest was 2.3 percent, "
                "and GDP grew by 6.3 percent a year. Suppose that taxes paid for everything except the interest.",
        "predict": "After ten years, is the debt about 79, 54, or 39 percent of GDP?",
        "do": "Read year 10. Then move the slider **g** from 0.063 to 0.02.",
        "look": "Did the debt in dollars fall? If not, what changed?",
        "more": "Put **g** back, and move **d** to 2. Does the debt still fall?",
        "code": 'pm.government_debt(b0=78.6, i=0.023, g=0.063, d=0, name="the United States").plot()',
        "section": "growth",
        "minutes": 4,
        "note": "The growth of 6.3 percent is nominal: it includes inflation. Both rates are averages of the 1950s from the book chapter (practice problem 7).",
    },
    {
        "title": "The Treasury spends more, and the neighbor does not lend more",
        "text": "In percent of GDP, the Treasury of Islandia spends 4 more on the coast guard. "
                "Households save as much as before, and Mainland lends 5, not more.",
        "predict": "Investment is 18. After the change, is it 18, 16, or 14?",
        "do": "Move the slider **G** from 20 to 24. Then move **I** until 5 come from abroad again.",
        "look": "Who pays for the coast guard in the end?",
        "more": "Households now save 2 more: move **C** from 67 to 65. How much investment can Islandia keep?",
        "code": "pm.saving_and_investment(C=67, I=18, G=20, T=17).plot()",
        "section": "saving",
        "minutes": 4,
        "note": "The text above the graph asks for another change, a lower T. Tell students to follow the steps here. "
                "It also says how much comes from abroad, so students can read the number while they move the slider.",
    },
    {
        "title": "Congress cuts the deficit in half",
        "text": "The United States has a debt of 99.5 percent of GDP and a primary deficit of about 2 percent. "
                "Interest and growth are both 4 percent. Congress cuts the primary deficit in half, for good.",
        "predict": "After 20 years, is the debt below 99.5 percent of GDP, about the same, or about 120?",
        "do": "Move the slider **d** from 2 to 1, and read year 20.",
        "look": "A politician says: a lower deficit means a lower debt. Is this true here?",
        "more": "Move **i** to 0.05. Which **d** keeps the debt constant?",
        "code": 'pm.government_debt(b0=99.5, i=0.04, g=0.04, d=2, name="the United States").plot()',
        "section": "path",
        "minutes": 3,
        "note": "The deficit is a flow, and the debt is a stock. The bathtub of the growth chapters helps: less water runs in, but it still runs in.",
    },
    {
        "title": "Pensions or health?",
        "text": "Two large U.S. programs: Social Security (pensions), and Medicare with Medicaid (health). "
                "In 2025 they cost 5.2 and 6.0 percent of GDP. The numbers after 2025 are official projections.",
        "predict": "Between 2035 and 2056, which one still rises by more than 1 percent of GDP: pensions, health, or both?",
        "do": "Run the cell. Read both lines in 2035 and in 2056.",
        "look": "More older people push up both lines. What else can make a program grow?",
        "more": 'Write **"other"** as a third name in the list. What happens to all other spending?',
        "code": 'pm.facts.government_spending_by_type(measure=["social security", "medicare and medicaid"], start=2000).plot()',
        "section": "parts",
        "minutes": 3,
        "note": "Both programs pay mainly for older people, but Medicaid also pays for poor people of all ages. The dashed lines are projections under the laws of today, and not a forecast of what Congress will do.",
    },
    {
        "title": "Two minutes about one government",
        "text": "Tell the story of one government and its debt since the year 2000, with one graph and one number.",
        "predict": "Take one country, and write what you expect: did the debt rise or fall in percent of GDP, and was it the deficits or the growth of GDP?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Compare **i**, **g**, and **d** in the table. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Indonesia"\npm.facts.debt_and_budget_balance(country, start=2000).plot()',
                 "pm.government_debt(country=country).table()",
                 'pm.government_debt(country=country).plot("data")'],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "In the table, i and g are averages for the country, and d is the average primary deficit: below zero, it is a surplus. "
                "The model does not explain every year. The text above the last graph names what it leaves out, such as help for banks.",
    },
]
