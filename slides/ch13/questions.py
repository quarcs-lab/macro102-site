# The questions of the class on Chapter 13. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/ch13-stabilization-policy-and-the-as-ad-framework.html"

DECK = {
    "label": "Chapter 13",
    "title": "Stabilization policy and the AS/AD framework",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/ch13/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "Islandia is the imaginary country of the book. Its central bank wants inflation of 2 percent. "
             "Short-run output is the distance between output and potential output, in percent.",
    # the sections of the chapter have long names, so the keys are words
    "sections": {
        "rule": ("The policy rule and the AD curve", "the-policy-rule-and-the-ad-curve"),
        "nominal": ("The rule for the nominal interest rate", "the-rule-for-the-nominal-interest-rate-and-richer-rules"),
        "ad": ("The aggregate demand curve", "fig.-1-the-aggregate-demand-curve"),
        "tough": ("An aggressive monetary policy rule", "fig.-3-an-aggressive-monetary-policy-rule"),
        "as": ("The Phillips curve as the AS curve", "the-phillips-curve-as-the-as-curve"),
        "asad": ("The AS/AD framework", "fig.-5-the-asad-framework"),
        "model": ("The AS/AD model: steady state and dynamics", "the-asad-model-steady-state-and-dynamics"),
        "shock": ("The first year after an inflation shock", "fig.-6-the-initial-response-to-an-inflation-shock"),
        "return": ("Three periods after an inflation shock", "fig.-8-three-periods-after-an-inflation-shock"),
        "episode": ("The effects of an inflation shock", "fig.-9-the-effects-of-an-inflation-shock-summary"),
        "disinflation": ("The dynamics of disinflation", "fig.-11-the-dynamics-of-disinflation"),
        "demand": ("A positive aggregate demand shock", "event-3-a-positive-aggregate-demand-shock"),
        "loop": ("The whole demand shock", "fig.-15-a-positive-aggregate-demand-shock-summary"),
        "fed": ("The federal funds rate, actual and predicted", "fig.-16-the-fed-funds-rate-actual-and-predicted"),
        "gaps": ("How closely does the Fed follow the rule?", "key-numbers-how-closely-does-the-fed-follow-the-rule"),
        "usloops": ("Inflation-output loops in the United States", "fig.-17-inflation-output-loops-in-the-u.s.-economy"),
        "loops": ("Loops in other countries", "loops-in-other-countries"),
        "vintages": ("Two vintages of the same year", "key-numbers-two-vintages-of-the-same-year"),
        "forecasts": ("Forecasting and the Great Recession", "fig.-18-forecasting-and-the-great-recession"),
        "oecd": ("Inflation in the OECD", "fig.-19-inflation-in-the-oecd"),
        "trust": ("Expectations and credibility", "expectations-and-credibility"),
        "free": ("Costless disinflation", "fig.-20-costless-disinflation-by-coordinating-expectations"),
        "uk": ("Nearly 300 years of inflation in the United Kingdom", "fig.-21-nearly-300-years-of-inflation-in-the-united-kingdom"),
        "end": ("Concluding remarks", "concluding-remarks"),
    },
    "sources": [
        "**Questions 1, 2, 3, 4, and 7.** The models of Chapter 13 with the numbers of Islandia, an imaginary country.",
        "**Question 5.** Federal Reserve Board and U.S. Bureau of Economic Analysis, through FRED; U.S. Congressional Budget Office.",
        "**Question 6.** OECD, Economic Outlook; World Bank, World Development Indicators.",
        "**Question 8.** Central banks, through the Bank for International Settlements; World Bank, World Development Indicators. "
        "Write `.sources()` after the model to see where each number of your country comes from.",
    ],
}

QUESTIONS = [
    {
        "title": "Inflation rises by two points",
        "text": "Inflation in Islandia rises from 4 to 6 percent. The central bank follows its rule, with m = 0.5 and a target of 2 percent.",
        "predict": "By how many points does the central bank raise its nominal interest rate: 1, 2, or 3?",
        "do": "Move the slider **pi** from 4 to 6, and compare the two nominal rates above the graph.",
        "look": "One part of the rise only keeps up with inflation. Which part makes loans more expensive?",
        "more": "Move **m** to 0, and move **pi** again. Does the central bank still fight inflation?",
        "code": "pm.taylor_rule(x=0).plot()",
        "section": "nominal",
        "minutes": 3,
        "note": "The rule on the slide before gives the real rate, and the question asks for the nominal rate. Many students answer 1. "
                "In the library, x = 0 means that this rule looks only at inflation. Question 5 changes that.",
    },
    {
        "title": "A new governor",
        "text": "Firms expect inflation of 6 percent, and the target is 2 percent. With m = 0.5, inflation falls to 4 percent in year 1, "
                "and output is 2 percent below potential. A new governor reacts three times as strongly.",
        "predict": "Draw the new AD curve. Is output now 2, 3, or 6 percent below potential?",
        "do": "Move the slider **m** from 0.5 to 1.5.",
        "look": "Why is the recession not three times as deep?",
        "more": "Move **b** to 1: spending reacts less to interest rates. What happens to inflation?",
        "code": 'pm.as_ad(pi_start=6).plot("diagram")',
        "section": "tough",
        "minutes": 4,
        "note": "Let students draw the new AD curve before they move the slider. A steep line sounds tough, so many draw it steeper. "
                "Do not show the mind map now: one of its branches has this curve.",
    },
    {
        "title": "The oil price is back to normal",
        "text": "Oil becomes expensive in Islandia, for one year only: a shock of 3 points. In year 1, inflation is 3.5 percent. "
                "In year 2, the shock is over.",
        "predict": "Where is inflation in year 2: at 2, at 2.75, or still at 3.5 percent?",
        "do": "Run the cell, and read inflation and output in years 2, 3, and 4.",
        "look": "The shock is over. Which curve is still in the wrong place, and why?",
        "more": "Move **nu** to 0.5: prices react less to a slump. Does the recession become shorter or longer?",
        "code": 'pm.as_ad().change(o=3).plot("path")',
        "section": "return",
        "minutes": 3,
        "note": "Hint for a quiet room: what do firms expect at the start of year 2?",
    },
    {
        "title": "From 8 to 2 percent",
        "text": "Inflation in Islandia is 8 percent. Now the central bank wants 2 percent. "
                "A gentle bank has m = 0.25, and a tough bank has m = 2.",
        "predict": "Add up the lost output of all years. Which bank loses less: the gentle one, the tough one, or neither?",
        "do": "Move the slider **m** to 0.25, and then to 2. Each time, read the total loss above the graph.",
        "look": "Compare the two recessions, year by year. What must happen before firms expect less inflation?",
        "more": "Move **nu** to 0.5. What happens to the total loss?",
        "code": 'pm.as_ad(pi_start=8).plot("path")',
        "section": "disinflation",
        "minutes": 4,
        "note": "The loss is in percent of the potential output of one year. The total appears above the graph only after a slider moves. Collect the votes for the three answers first, "
                "and write them on the board.",
    },
    {
        "title": "The Fed and the rule in three years",
        "text": "The Fed is the central bank of the United States. In 1975, 2009, and 2022, its interest rate was below our rule.",
        "predict": "In which year was the distance smallest? In which years does it shrink when the rule also looks at output?",
        "do": "Run the cell, and read the three years. Then move **x** from 0 to 0.5: now the rule also looks at output.",
        "look": "One of the three gaps disappears. What was special about that year?",
        "more": "Move **r_bar** to 0. Does a lower normal interest rate explain 2022?",
        "code": 'pm.taylor_rule(country="United States", x=0).plot("data")',
        "section": "fed",
        "minutes": 4,
        "note": "Our rule looks only at inflation (x = 0). The graph has averages of each year. "
                "Ask first what the room knows about output in the three years.",
    },
    {
        "title": "A boom in the United Kingdom",
        "text": "In 1988, output in the United Kingdom was 5.7 percent above potential. Inflation was 4.2 percent.",
        "predict": "When was inflation highest: in 1988, in 1990, or in 1993?",
        "do": "Run the cell. Start at 1986, and follow the thin line from year to year until 1995.",
        "look": "In which direction does the line turn? Tell the story of each side of the loop with the AS curve or the AD curve.",
        "more": "Write **\"Sweden\"** in the place of the United Kingdom. Is the loop the same?",
        "code": 'pm.facts.short_run_output_and_inflation(\n    country="United Kingdom", inflation="level", start=1986, end=1995).plot()',
        "section": "loops",
        "minutes": 4,
        "note": "The straight line in the graph is not the story: it says that boom years have only a little more inflation. "
                "The order of the years is the story.",
    },
    {
        "title": "When firms believe the central bank",
        "text": "Inflation is 6 percent, and the target is 2 percent. Half of the firms believe the target. "
                "On average, firms expect 4 percent.",
        "predict": "Without trust, the total loss of output is 4 percent. Is it now 4, 2, or 0 percent?",
        "do": "There is no slider for trust. When firms expect 2 points less, AS starts 2 points lower: "
              "move **o** from 0 to -2.",
        "look": "What can trust do that a higher interest rate cannot do?",
        "more": "All firms believe it: move **o** to -4. What is left of the recession?",
        "code": 'pm.as_ad(pi_start=6).plot("diagram")',
        "section": "free",
        "minutes": 3,
        "note": "Say this before students start: the page calls o an inflation shock, and here it stands for trust. "
                "AS is expected inflation, plus the effect of output, plus o. So 2 points less expected inflation and o = -2 give the same curve, "
                "and the same years after it. The text above the graph gives the total loss after the slider moves. Compare with question 4: "
                "there, the reaction of the bank did not change the total.",
    },
    {
        "title": "Two minutes about one central bank",
        "text": "Tell the story of one central bank in one period, with one graph and one number.",
        "predict": "Take one country, and write what you expect: was its interest rate above or below the rule when inflation was high?",
        "do": "Write its name in the first line, and run the two cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and what the rule does not see in this country.",
        "open": True,
        "code": ['country = "Brazil"\npm.taylor_rule(country=country).plot("data")',
                 "pm.facts.inflation(country, start=2000).plot()"],
        "section": "end",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The first graph has 46 countries, such as Japan, Bolivia, Peru, Indonesia, India, and South Africa. "
                "Countries with the euro have no interest rate of their own: France, Italy, and Spain end in 1998, and Germany does not work. "
                "The graph says above it which inflation it uses.",
    },
]
