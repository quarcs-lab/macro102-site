# The questions of the class on Chapter 7. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch07-the-labor-market-wages-and-unemployment.html"

DECK = {
    "label": "Chapter 7",
    "title": "The labor market, wages, and unemployment",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch07/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book. In its labor market, firms want workers and people want jobs. "
             "Employment and wages there are round numbers, and not data.",
    # the sections of a chapter have no numbers in the slides, so the keys are words
    "sections": {
        "measure": ("Measuring the labor market", "measuring-the-labor-market"),
        "share": ("The U.S. employment-population ratio", "fig.-1-the-u.s.-employment-population-ratio"),
        "rate": ("The U.S. unemployment rate", "fig.-2-the-u.s.-unemployment-rate"),
        "market": ("The labor market", "fig.-3-the-labor-market"),
        "tax": ("An income tax", "fig.-4-an-income-tax-at-rate-τ"),
        "demand": ("A reduction in labor demand", "fig.-5-a-reduction-in-labor-demand"),
        "rigid": ("Labor demand falls with a rigid wage", "fig.-6-a-reduction-in-labor-demand-with-wage-rigidity"),
        "bathtub": ("The bathtub model of unemployment", "the-bathtub-model-of-unemployment"),
        "path": ("The bathtub model in a figure", "the-bathtub-model-of-unemployment-1"),
        "world": ("Unemployment around the world", "unemployment-around-the-world"),
        "premium": ("College and high school wages", "fig.-8-college-versus-high-school-wages-and-employment"),
        "race": ("The rising return to education", "fig.-9-understanding-the-rising-return-to-education"),
        "value": ("Present discounted value", "present-discounted-value"),
        "degree": ("The return to education", "the-return-to-education"),
        "factory": ("U.S. employment in manufacturing", "fig.-10-u.s.-employment-in-manufacturing"),
        "top": ("Income inequality in the United States and France", "fig.-11-income-inequality-in-the-united-states-and-france"),
        "groups": ("Growth by income percentile", "fig.-12-economic-growth-by-income-percentile"),
        "end": ("Concluding remarks", "concluding-remarks"),
        "problems": ("Practice problems", "practice-problems"),
    },
    "sources": [
        "**Questions 2, 3, 4, and 7.** The models of Chapter 7 with the numbers of Islandia, an imaginary country.",
        "**Question 1.** U.S. Bureau of Labor Statistics, Current Population Survey, through FRED. Other countries: International Labour Organization, ILOSTAT.",
        "**Question 5.** The bathtub model of Chapter 7. Unemployment: International Monetary Fund, World Economic Outlook Database. The data have no job flows of Spain, so 1 percent is an assumption.",
        "**Question 6.** Economic Policy Institute, State of Working America Data Library. Other countries: OECD, Education at a Glance.",
        "**Question 8.** The unemployment rate: national statistics through FRED, the OECD, and the International Monetary Fund. The two shares: International Labour Organization, ILOSTAT.",
    ],
}

QUESTIONS = [
    {
        "title": "The same unemployment rate, 26 years later",
        "text": "In April 2000, 3.8 percent of the U.S. labor force was unemployed, and 64.7 percent of all adults had a job. "
                "In September 2026, unemployment was almost the same: 4.2 percent.",
        "predict": "Which share of adults had a job in September 2026: about 59, 62, or 65 percent?",
        "do": "Run the cell. Compare April 2000 with the last month.",
        "look": "An adult is employed, unemployed, or out of the labor force. Which group grew?",
        "more": "Write **\"Japan\"** in the place of the United States. Is the story the same?",
        "code": 'pm.facts.employment_rate("United States", start=2000).plot()',
        "section": "share",
        "minutes": 3,
        "note": "The identity of the slide before helps: the share with a job is 1 minus u, times the share in the labor force. "
                "If u is the same, only the second part can move.",
    },
    {
        "title": "A tax on work",
        "text": "The government of Islandia takes 40 percent of each wage as a tax. Without the tax, the wage is 55, and 45 people work.",
        "predict": "Who pays the tax: the firms, the workers, or both? How many people still work: about 40, 31, or 27?",
        "do": "Move the slider **tau** from 0 to 0.40. Compare what firms pay with what workers keep.",
        "look": "The workers owe the tax. Why does the wage that firms pay change too?",
        "more": "Move **tau** back to 0.20. Does half of the tax cost half of the jobs?",
        "code": "pm.labor_market(tau=0).plot()",
        "section": "tax",
        "minutes": 4,
        "note": "Hint for a quiet room: people decide how much to work from what they keep. A common mistake is that the workers pay "
                "everything. Another one is that 40 percent of the jobs disappear.",
    },
    {
        "title": "The wage cannot fall",
        "text": "Fuel becomes dear in Islandia, and each worker is worth 30 less for the firms. But long contracts keep the wage at 55.",
        "predict": "When the wage can fall, employment falls by 15. By how much does it fall now: 15, 22, or 30?",
        "do": "Move the slider **a_d** from 100 to 70.",
        "look": "How many people still want to work at a wage of 55? Who gains from the rigid wage, and who loses?",
        "more": "Move **a_d** back to 100, and **w_bar** up to 60, like a minimum wage. How many people find no job?",
        "code": "pm.labor_market(w_bar=55).plot()",
        "section": "rigid",
        "minutes": 3,
        "note": "The same fall in demand as on the last slide of Act I. Only the wage is different now. "
                "The text above the graph asks for two numbers: the jobs that disappear with a rigid wage, and with a flexible one.",
    },
    {
        "title": "A law against layoffs",
        "text": "Each month in Islandia, 1 percent of the employed lose their job, and 20 percent of the unemployed find one. "
                "A new law makes it costly to fire workers. Now 0.8 percent lose their job, but only 15 percent find one.",
        "predict": "Unemployment was 4.8 percent. Does it fall, stay the same, or rise?",
        "do": "Move the slider **s** from 0.010 to 0.008. Then move **f** from 0.20 to 0.15.",
        "look": "Which change is stronger? Who gains from the law, and who loses?",
        "more": "Keep **s** at 0.008. Which value of **f** gives 4.8 percent again?",
        "code": 'pm.bathtub().plot("natural rate")',
        "section": "bathtub",
        "minutes": 4,
        "note": "Most students say that it falls, because fewer people lose their job. Ask what a firm does before it hires, "
                "when it knows that it cannot fire.",
    },
    {
        "title": "Unemployment in Spain",
        "text": "Since 1990, unemployment in Spain was 16.5 percent on average. "
                "Suppose that 1 percent of the employed lose their job each month, as in Islandia.",
        "predict": "How long does an unemployed person then search for a job, on average: 5, 10, or 20 months?",
        "do": "Move the slider **f** down until the black line meets the average. The search lasts 1/**f** months.",
        "look": "The search lasts 5 months in Islandia. What could make Spain so different?",
        "more": "Move **f** back to 0.20, and **s** up to 0.04. What is different for the workers?",
        "code": 'pm.bathtub(country="Spain").plot("data")',
        "section": "world",
        "minutes": 4,
        "note": "The data give only the unemployment rate. The 1 percent is an assumption, and the last line of the task shows that it matters. "
                "The right value is the first one of the slider.",
    },
    {
        "title": "College and wages since 1979",
        "text": "In 1979, 18 percent of U.S. workers had a college degree. They earned 29 percent more than workers "
                "who only finished high school. In 2025, 42 percent had a degree.",
        "predict": "How much more did they earn in 2025: 30, 55, or 80 percent? Was the change larger before or after 2000?",
        "do": "Run the cell. Look at 1979, at 2000, and at 2025.",
        "look": "Use demand and supply. What do the two lines together say about the firms?",
        "more": "Write **\"South Korea\"** in the place of the United States. What happened there?",
        "code": 'pm.facts.wages_and_education("United States", start=1979).plot()',
        "section": "premium",
        "minutes": 3,
        "note": "The gap between the two wages is the college wage premium, and the library uses this name. "
                "For South Korea, the value of 2021 is far from its neighbors, so do not read it. The OECD compares workers in a simpler way there.",
    },
    {
        "title": "The race between schools and firms",
        "text": "In Islandia, 60 college graduates work for a wage of 66. Then more people finish college, "
                "and the same number accepts 10 less.",
        "predict": "The wage falls. How much more must firms value a graduate to bring it back to 66: less than 10, exactly 10, or more?",
        "do": "Move the slider **a_s** from 30 to 20. Then raise **a_d** from 90 until the wage is back at 66.",
        "look": "Compare the slopes **b_d** and **b_s**. Why do they matter?",
        "more": "The 1970s: move **a_s** to 5 and **a_d** to 100. What is the wage?",
        "code": 'pm.labor_market(a_d=90, b_d=0.4, a_s=30, b_s=0.6, name="the graduates of Islandia").plot()',
        "section": "race",
        "minutes": 4,
        "note": "The line of supply moves down when more people finish college. The slider of a_d moves in steps of 1, "
                "so the wage passes 66 between two steps. Ask for the wage after the first move too.",
    },
    {
        "title": "Two minutes about one country",
        "text": "Tell the story of work in one country, with one graph and one number.",
        "predict": "Take one country, and write what you expect: is unemployment high, and do more or fewer people have a job than in 1991?",
        "do": "Write its name in the first line, and run the three cells one after another. If a cell has no data, go on with the next one.",
        "look": "Keep one graph. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Indonesia"\npm.facts.unemployment_rate(country).plot()',
                 "pm.facts.employment_rate(country).plot()",
                 'pm.facts.number_of_jobs(country, measure="manufacturing share").plot()'],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The three graphs show the unemployment rate, the share of adults with a job, and the share of jobs in manufacturing. "
                "About 120 countries have an unemployment rate, and almost all of them have the other two. Nepal, Laos, Cambodia, Bangladesh, Kenya, "
                "Ghana, and Ethiopia have no unemployment rate here. Then the cell says so, and the students use the other two graphs.",
    },
]
