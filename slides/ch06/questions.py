# The questions of the class on Chapter 6. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch06-growth-and-ideas.html"

DECK = {
    "label": "Chapter 6",
    "title": "Growth and ideas",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch06/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book. Its people build boats with tools and with ideas, "
             "such as the drawing of a better hull. Some of them do research, and the others build. "
             "In the model, Islandia uses only its own ideas.",
    # the sections of a chapter have no numbers, so the keys are words
    "sections": {
        "ideas": ("The economics of ideas", "the-economics-of-ideas"),
        "code": ("Checking the key results", "checking-the-key-results"),
        "fixed": ("A fixed cost leads to increasing returns", "fig.-1-a-fixed-cost-leads-to-increasing-returns"),
        "price": ("Pricing at marginal cost", "key-numbers-pricing-at-marginal-cost"),
        "software": ("Fixed costs in practice: software", "fig.-7-the-word-processor-production-function"),
        "romer": ("The Romer model", "the-romer-model"),
        "predicts": ("What the Romer model predicts", "what-the-model-predicts-1"),
        "path": ("The balanced growth path", "fig.-2-the-balanced-growth-path-in-the-romer-model"),
        "research": ("A rise in research productivity", "fig.-3-a-rise-in-research-productivity"),
        "share": ("A rise in the research share", "fig.-4-a-rise-in-the-research-share"),
        "best": ("The best research share", "key-numbers-the-best-research-share"),
        "combined": ("Combining Solow and Romer", "combining-solow-and-romer"),
        "invest": ("A rise in the investment rate", "fig.-8-output-after-a-rise-in-the-investment-rate"),
        "prices": ("The real price of industrial commodities", "fig.-5-the-real-price-of-industrial-commodities"),
        "forty": ("Beyond the six: 40 commodities", "beyond-the-six-40-commodities"),
        "slowdown": ("A slowdown in economic growth?", "fig.-6-a-slowdown-in-u.s.-economic-growth"),
        "accounting": ("Growth accounting", "growth-accounting"),
        "table": ("The slowdown and growth accounting", "key-numbers-the-slowdown-and-growth-accounting-table-6.2"),
        "world": ("Beyond the United States", "beyond-the-united-states"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 1, 3, 4, and 5.** The models of Chapters 4 and 6 with the numbers of Islandia, an imaginary country.",
        "**Questions 2, 7, and 8.** Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015).",
        "**Question 6.** Jacks (2019), Cliometrica 13(2); World Bank, Commodity Price Data; consumer prices of the "
        "U.S. Bureau of Labor Statistics, through FRED.",
    ],
}

QUESTIONS = [
    {
        "title": "Two more boatyards, and a better drawing",
        "text": "Islandia opens two more boatyards, each with as many machines K and workers L as the first. "
                "Later, a new drawing triples the ideas A.",
        "predict": "How many times the old output after the first step, and after both: 3 and 6, 3 and 9, or 9 and 27?",
        "do": "Move the sliders **K** and **L** from 1 to 3. Then move **A** from 1 to 3.",
        "look": "Each new yard needs its own machines and workers. What about the drawing?",
        "more": "Move all three sliders to 2. What is the rule?",
        "code": "pm.production().plot()",
        "section": "ideas",
        "minutes": 3,
        "note": "The graph is the production function of Chapter 4, and A was a fixed number there. Now A is the stock of ideas. "
                "The graph calls it total factor productivity. The text above the graph gives the new output.",
    },
    {
        "title": "Do large countries win?",
        "text": "In a large country, many people can invent, and many buyers share the cost of research. India has 1.4 billion people.",
        "predict": "Across 150 countries, are the people of large countries richer, poorer, or is there no clear pattern?",
        "do": "Run the cell. Find India, and then the richest countries of the graph.",
        "look": "Where do the ideas in your phone come from? What does this say about the size of a country?",
        "more": "Write **\"Switzerland\"** in the place of \"India\". How can so few people be so rich?",
        "code": 'pm.relationship("population", "gdp_per_person", year=2023, log="both").plot(country="India")',
        "section": "predicts",
        "minutes": 3,
        "note": "The slides before give good reasons to expect that large countries are richer. Let students say this first. "
                "Both axes are ratio scales. The graph leaves out countries with fewer than one million people.",
    },
    {
        "title": "The population grows more slowly",
        "text": "Islandia uses only its own ideas. Now its population growth falls from 5 to 2 percent a year. "
                "The share of researchers stays the same.",
        "predict": "In the long run, does income per person grow faster than before, at the same rate, or more slowly?",
        "do": "Move the slider **n** from 0.05 to 0.02, and look at the slope of the path.",
        "look": "Fewer new mouths to feed, and fewer new minds: which one decides here, and why?",
        "more": "Move **n** back to 0.05, and **gamma** from 0.6 to 0.3. What do ideas do now?",
        "code": 'pm.romer().plot("path")',
        "section": "romer",
        "minutes": 4,
        "note": "On a ratio scale the slope of the path is the growth rate. In the first year nothing changes, because the stock of ideas is still "
                "the old one, so compare the slopes at the end. Many students remember Chapter 5, where more people make capital per person smaller.",
    },
    {
        "title": "Research becomes eight times as productive",
        "text": "AI makes each researcher in Islandia eight times as productive. Until now, output per person grew by 3 percent a year.",
        "predict": "How fast does it grow in the first year, and in the long run? Choose twice: 3, 22, or 24 percent.",
        "do": "Move the slider **z** from 1 to 8, and follow the growth rate.",
        "look": "The researchers stay as productive as in year 0. What happens to growth, and why?",
        "more": "Move **z** to 2. How fast is the first year now?",
        "code": 'pm.romer().plot("growth")',
        "section": "research",
        "minutes": 4,
        "note": "Collect two numbers from each group. The scenario is not a forecast. A hint for a quiet room: compare the ideas of one "
                "year with the ideas that are already there.",
    },
    {
        "title": "Half of the people go into research",
        "text": "In Islandia, 3 percent of the people do research. The government raises this share to 50 percent.",
        "predict": "What happens to output per person in year 0: a rise, a fall of 5 percent, or a fall by almost a half? And after 75 years?",
        "do": "Move the slider **l** from 0.03 to 0.50. Compare the paths in year 0 and at the end.",
        "look": "In year 0 the stock of ideas is the same. What is different, and what comes later?",
        "more": "Move **l** back to 0.35. Is more research always better?",
        "code": 'pm.romer(l=0.03).plot("path")',
        "section": "share",
        "minutes": 4,
        "note": "Ask for year 0 first. Most students expect that the gain comes at once. The letter l is the research share, and the graph has a ratio scale.",
    },
    {
        "title": "A century of copper",
        "text": "Between 1900 and 2000, the industry of the world used more and more copper. The copper in the ground is limited.",
        "predict": "Take out general inflation. What was the price of copper in 2000, compared with 1900: four times as high, the same, or a quarter?",
        "do": "Run the cell. Point at 1900, and then at 2000.",
        "look": "Demand rose a lot. What must have happened to supply, and what made it possible?",
        "more": "Write **\"oil\"** in the place of \"copper\". Is it the same story?",
        "code": 'pm.facts.commodity_prices("copper").plot()',
        "section": "prices",
        "minutes": 4,
        "note": "Ask for a show of hands for each of the three answers, and let one student from each group explain. "
                "The price is an index, with 100 in 1900.",
    },
    {
        "title": "What slowed down in Japan?",
        "text": "Output in Japan grew by more than 4 percent a year in the 1980s, and by only 1.5 percent a year in the 1990s.",
        "predict": "Growth has three sources: more machines, more workers, and productivity. Which one lost the most?",
        "do": "Run the cell. Compare the bars of the 1980s and of the 1990s.",
        "look": "Nobody measures productivity directly. What can be hidden in this number, apart from new ideas?",
        "more": "Choose the United States under \"Find a country\". When was its best decade for productivity?",
        "code": 'pm.growth_accounting(country="Japan").plot("data")',
        "section": "accounting",
        "minutes": 4,
        "note": "The bars are the three terms of the equation on the slide before. Here labor is the number of workers, "
                "so the work of better educated people counts as productivity. The graph is about total output, and not output per person.",
    },
    {
        "title": "Two minutes about growth in one country",
        "text": "Tell the story of growth in one country since 1970, with one graph and one number.",
        "predict": "Take one country, and write what you expect: was its growth steady, or did it change? What gave more, machines, workers, or productivity?",
        "do": "Write its name in the first line, and run the three cells one after another. If a cell has no data, go on with the next one.",
        "look": "Keep one graph. Write the fact, the number, and what you do not know yet.",
        "open": True,
        "code": ['country = "Bolivia"\npm.facts.income_per_person(country, measure="Penn World Table", form="growth", average=10, start=1970).plot()',
                 'pm.romer().plot("data", country=country)',
                 'pm.growth_accounting(country=country).plot("data")'],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The first graph has 185 countries. The other two need complete data since 1970, so they leave out many countries, and the cell says so. "
                "The second graph has no data for the states that became independent around 1990, such as Kazakhstan, Uzbekistan, Russia, and Ukraine. "
                "The third one has about 110 countries, and also leaves out Nepal, Laos, and Mongolia. These students use the first graph. "
                "Venezuela is left out of both, because hyperinflation broke its data.",
    },
]
