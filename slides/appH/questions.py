# The questions of the class on Appendix H. This file is the only place to edit them.
# class_pair.py (skill write-slides, repository macro102) writes them into the notebook and the slides.
# There are no answers here: the slides that follow each question give them.

BOOK = "https://quarcs-lab.github.io/macro102-site/notebooks/appH-dsge-modeling-with-python.html"

DECK = {
    "label": "Appendix H",
    "title": "DSGE modeling with Python",
    "page": BOOK,
    "slides": "https://quarcs-lab.github.io/macro102-site/slides/appH/",
    "library": "7f937a64b39b6eca2894ea0780f15f73b8c573e6",   # pymacro102 0.8.0
    "minutes": 90,
    "intro": "In some cells you change one number and run the cell again. Islandia is the imaginary country of the book.",
    "sections": {
        "H.1": ("What a DSGE model is", "h.1-what-a-dsge-model-is-and-what-estimating-one-means"),
        "H.2": ("The Snowdrop paper", "h.2-the-snowdrop-paper"),
        "H.3": ("Setup", "h.3-setup"),
        "H.4": ("Rational expectations from small pieces", "h.4-rational-expectations-from-small-pieces"),
        "H.5": ("Anatomy of a Snowdrop model file", "h.5-anatomy-of-a-snowdrop-model-file"),
        "H.6": ("The AS/AD model of Chapter 13", "h.6-your-first-model-file-the-asad-model-of-chapter-13"),
        "H.7": ("A monetary policy model with expectations", "h.7-the-papers-example-a-monetary-policy-model-with-expectations"),
        "H.8": ("A real business cycle model", "h.8-a-real-business-cycle-model"),
        "H.9": ("State space and the Kalman filter", "h.9-from-model-to-data-state-space-and-the-kalman-filter"),
        "H.10": ("Maximum likelihood from small pieces", "h.10-maximum-likelihood-from-small-pieces"),
        "H.11": ("Estimating the model of Ireland (2004)", "h.11-estimating-ireland-2004-by-maximum-likelihood"),
        "H.12": ("Bayesian estimation", "h.12-bayesian-estimation-priors-and-the-posterior-mode"),
        "H.13": ("Going further", "h.13-going-further"),
        "H.14": ("Concluding remarks", "h.14-concluding-remarks"),
    },
    "sources": [
        "**Questions 1 and 8.** The DSGE model of Chapter 15. Productivity and its persistence come from the Penn World Table 11.0 (Feenstra, Inklaar, and Timmer 2015).",
        "**Questions 2, 3, and 6.** The small models of Appendix H, Sections H.4 and H.9, with the numbers of the book.",
        "**Question 4.** The AS/AD model of Chapter 13 with the numbers of Islandia, an imaginary country.",
        "**Question 5.** The Phillips curve of the example in Goumilevski and Otterson (2025), Section H.7.",
        "**Question 7.** The estimate from the data of the United States, 1948 to 2002: Appendix H, Section H.11, with the model of Ireland (2004). The belief comes from an exercise of Section H.12.",
    ],
}

QUESTIONS = [
    {
        "title": "A shock that lasts",
        "text": "In 2009, productivity in the United States was 0.8 percent below its trend. In the model, 80 percent of this distance is left after one quarter: rho is 0.8. Half of it is gone after 3 quarters.",
        "predict": "With rho = 0.9, when is half of it gone: after about 3.5, 5, or 7 quarters?",
        "do": "Run the cell. Move the slider **rho** to 0.9, and read the text above.",
        "look": "The number rho went up by only 0.1. Why does the shock last so much longer?",
        "more": "Move **rho** to 0.95. What happens now?",
        "code": 'pm.dsge(country="United States", year=2009).plot("impulse response")',
        "section": "H.1",
        "minutes": 3,
        "note": "The number for the United States is 0.795, and the slider moves in steps of 0.01. The slider A is the size of the shock: leave it. "
                "Hint for a quiet room: with 0.8, how much is lost in one quarter? And with 0.9?",
    },
    {
        "title": "Costs that stay high",
        "text": "Today, costs rise by 1, and a part rho of it is left after each quarter. Firms look at all future costs when they set prices, so inflation today is a sum. With rho = 0.8, it jumps by 0.5.",
        "predict": "With rho = 0.9, by how much does inflation jump today: 0.55, 0.75, or 1?",
        "do": "Run the cell. Then write **0.9** for rho, and run it again.",
        "look": "The costs of today are the same in both cases. Why do firms raise their prices more?",
        "more": "Write **0** for rho. Which part of the sum is left?",
        "code": 'import plotly.express as px\n'
                'a, b = 0.9, 0.14     # the weight of the next quarter, and the effect of costs\n'
                'rho = 0.8            # change this number\n'
                'parts = [b * (a * rho)**j for j in range(200)]\n'
                'px.bar(x=list(range(30)), y=parts[:30], title=f"Inflation jumps by {sum(parts):.2f}",\n'
                '       labels={"x": "Costs in this many quarters", "y": "Part of the jump of today"})',
        "section": "H.4",
        "minutes": 3.5,
        "note": "Each bar is one term of the sum on the last slide. The first bar has the costs of today, and the others have the expected costs of later quarters. "
                "The title of the graph gives the sum.",
    },
    {
        "title": "Five paths of inflation",
        "text": "Inflation can start on the rule, or a little above or below it. Then the model fixes the gap: the gap of today is a times the gap of the next quarter.",
        "predict": "With a = 1.1, how many of the five paths stay close to the rule: none, one, or all?",
        "do": "Run the cell with a = 0.9. Then write **1.1** for a, and run it again.",
        "look": "All five paths fit the equation. In which case does the model tell you what inflation will be?",
        "more": "Write **1**. What do the paths do now?",
        "code": 'import plotly.express as px\n'
                'a = 0.9              # change this number\n'
                'starts = [0.10, 0.05, 0, -0.05, -0.10]\n'
                'paths = {f"starts at {s}": [s / a**t for t in range(30)] for s in starts}\n'
                'px.line(paths, range_y=[-2.2, 2.2], title="The gap between inflation and the rule",\n'
                '        labels={"index": "Quarter", "value": "Gap", "variable": "Path"})',
        "section": "H.4",
        "minutes": 3.5,
        "note": "Let students first say what happens with a = 0.9. If a times the gap of the next quarter is the gap of today, then the gap of the next quarter is the gap of today divided by a. "
                "The letter a is the weight of the inflation that people expect for the next quarter.",
    },
    {
        "title": "A tougher central bank",
        "text": "An oil shock adds 2 points to inflation in Islandia, the country of the book. With m = 0.5, it loses 2 percent of the output of one year in all.",
        "predict": "The central bank now reacts twice as strongly: m = 1. Is the loss of all years smaller, equal, or larger?",
        "do": "Move the slider **m** from 0.5 to 1. Read the text above the graph.",
        "look": "Compare the first year with all years. What does the tougher bank change?",
        "more": "Move **nu** from 1 to 0.5: inflation reacts less to output. What happens to the loss?",
        "code": 'pm.as_ad(o=2).plot("path")',
        "section": "H.6",
        "minutes": 3,
        "note": "The letter m is the response of the real interest rate to one point of inflation above the target. Leave the other sliders. "
                "This is Event 1 of Chapter 13, so students have seen the case with m = 0.5.",
    },
    {
        "title": "A boom and a slump of the same size",
        "text": "In this Phillips curve, the output gap moves prices along a curved line. Output cannot be more than 4.9 percent above normal.",
        "predict": "Is the push of a boom of 3 percent as strong as the pull of a slump of 3 percent, twice as strong, or four times?",
        "do": "Run the cell. Read the line at 3 and at -3.",
        "look": "Where does the curve leave a straight line through 0, and why?",
        "more": "Write **0.1** for the limit g: more free capacity. How different are the two sides now?",
        "code": 'import plotly.express as px\n'
                'g = 0.049            # the limit: 4.9 percent above normal output\n'
                'gaps = [n / 1000 for n in range(-30, 31)]\n'
                'effects = [g**2 / (g - y) - g for y in gaps]\n'
                'px.line(x=[100 * y for y in gaps], y=[100 * e for e in effects], markers=True,\n'
                '        labels={"x": "Output gap, percent", "y": "Effect on prices, before its weight, percent"})',
        "section": "H.7",
        "minutes": 3.5,
        "note": "The formula is the one of the slide with the second model. The vertical axis shows the term before its weight in the equation, so compare the two sides and do not read the numbers as inflation. "
                "Students move the mouse over the line, or touch it on a phone.",
    },
    {
        "title": "A noisy number for the output gap",
        "text": "Each quarter, a central bank gets a new number for the output gap, with an error. When the size of the error is 1, the filter moves 60 percent of the way from its forecast to the new number.",
        "predict": "With an error of 2, how far does it move: 60, 35, or 10 percent?",
        "do": "Run the cell. Then write **2** for the noise, and run it again.",
        "look": "Does the filter now trust the model more, or the data? Is this a good idea?",
        "more": "Write **0.25**: almost no error. What happens?",
        "code": 'rho, shock = 0.9, 1  # how much of the gap stays, and the size of the shocks\n'
                'noise = 1            # change this number\n'
                'P = shock**2 / (1 - rho**2)\n'
                'for quarter in range(50):\n'
                '    forecast = rho**2 * P + shock**2           # uncertainty of the forecast\n'
                '    K = forecast / (forecast + noise**2)       # the Kalman gain\n'
                '    P = (1 - K) * forecast                     # uncertainty after the new number\n'
                'print(f"The filter moves {100 * K:.0f} percent of the way to the new number.")',
        "section": "H.9",
        "minutes": 3,
        "note": "Students do not have to read the lines of the loop: they change the noise. The loop runs 50 quarters, until the uncertainty is the same in every quarter. "
                "The sizes are standard deviations.",
    },
    {
        "title": "How strongly does the Fed react?",
        "text": "The data say: one point more inflation raises the interest rate of the United States by 0.36 points in the same quarter. An economist believes 0.50. Both have an uncertainty of 0.05, so the estimate is 0.43.",
        "predict": "The economist is now five times surer: 0.01. Is the estimate 0.43, 0.46, or 0.49?",
        "do": "Run the cell. Then write **0.01** for belief_error, and run it again.",
        "look": "The data did not change. What should a study tell you about its estimate?",
        "more": "Write **0.2**: an economist who is not sure. Who decides now?",
        "code": 'data, data_error = 0.36, 0.05      # the estimate from the data, and its uncertainty\n'
                'belief, belief_error = 0.50, 0.05  # change the second number\n'
                'sure_data = 1 / data_error**2\n'
                'sure_belief = 1 / belief_error**2\n'
                'weight = sure_belief / (sure_belief + sure_data)\n'
                'print(f"The belief has {100 * weight:.0f} percent of the weight.")\n'
                'print(f"Estimate: {weight * belief + (1 - weight) * data:.2f}")',
        "section": "H.12",
        "minutes": 3.5,
        "note": "The estimate is the coefficient of inflation in the policy rule, from the data of 1948 to 2002. Its standard error in the appendix is 0.051, rounded to 0.05 here. "
                "The cell uses a short formula for one parameter alone. The full model moves all parameters together.",
    },
    {
        "title": "Two minutes about one country",
        "text": "When productivity falls in one country, how long does it last, and does output fall with it? Tell the story with one graph and one number.",
        "predict": "Take one country, and write what you expect: does a shock last longer there than in the United States, or shorter?",
        "do": "Write its name in the first line, and run the three cells one after another.",
        "look": "Keep one graph. Write the fact, the number, and one event of the country that this model does not explain.",
        "open": True,
        "code": ['country = "Chile"\npm.dsge(country=country)',
                 'pm.dsge(country=country).plot("data")',
                 'pm.dsge(country=country).plot("impulse response")'],
        "section": "H.14",
        "minutes": 4,
        "note": "Start it in class and let students finish at home. In the next class, three or four students present, two minutes each. "
                "The number rho in the first table is the persistence, and the United States has 0.795. "
                "120 countries work. Some others, such as Vietnam, Pakistan, and Uganda, have no productivity data: then students choose another country.",
    },
]
