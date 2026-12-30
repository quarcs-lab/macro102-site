# Prompts for the mind maps of Appendices J and K

Working file for the branch `mindmaps-j-k`. It is not part of the book and is not merged.

Style: the macro-dark preset of the draw-mindmap skill. Style reference (style only, never its content):
`images/mindmaps/appI-the-dsge-model-of-smets-and-wouters-v2.png`. One Codex run per picture, about 1672 x 941, no upscaling.
`-i` takes several values: put another option after it, and close stdin (`< /dev/null`).

Check: read every word in the real pixels, whole and in zoomed quarters. Only the listed labels, spelled exactly; no other words,
numbers, logos, flags or signatures; nothing cut off. Repair a flaw with an edit that changes only that place. After two failed
edits of the same thing, simplify it.

## Shared opening (both prompts)

Create a 16:9 landscape illustrated radial MIND MAP for a university lecture slide.
STYLE: hand-drawn ink illustration with light cross-hatching and soft colour fills, slightly sketchy lines, on a solid deep navy
background (#0f172a). Labels in a clean, legible sans-serif (Inter-like), near-white (#f1f5f9). Large labels, readable on a
projector. Formulas typeset exactly as given. Generous margins, nothing within 4 percent of an edge. No logos, no flags, no
watermark, no author name, no text beyond the labels listed.

## Prompt J

CENTRE (large oval, dominant): "J. Balance of Payments and Exchange Rates" and below it, smaller: "Where does foreign money come
from, and what holds an exchange rate?" Small sketch in the centre: a cargo ship and a central bank building joined by a stream of
coins that flows both ways.
THREE BRANCHES, curved and tapering, radiating from the centre, each ending in an oval with its title:
1. CYAN (#38bdf8) branch "Where foreign money comes from" with offshoots:
   - "Every payment is written twice" [an open ledger with two columns]
   - "Current account = saving − investment" [a piggy bank and a factory on a balance]
   - "Lenders can stop at any time" [a tap that a hand is closing]
   - "Bolivia, 2014 to 2025: reserves −96% (−75% with gold)" [a tall stack of coins, then a tiny stack beside a few gold bars, with a downward arrow]
2. LAVENDER (#a78bfa) branch "How a central bank holds a rate" with offshoots:
   - "It buys and sells its own money" [a central bank window exchanging coins in both directions]
   - "Money: M = DC + FX/E" [two pipes filling one basin]
   - "On a peg, new credit leaves as reserves" [a basin that is filled from above and loses the same amount through a drain]
   - "Choose two: fixed rate, free capital, own policy" [a triangle with three corner icons, two of them lit]
3. EMERALD (#34d399) branch "Fixed or flexible" with offshoots:
   - "A fixed rate anchors prices" [an anchor tied to a price tag]
   - "A flexible rate absorbs shocks" [a coin on a spring]
   - "Debts in dollars change the answer" [a balance tipped by a heavy weight]
   - "Every argument has a condition" [a checklist with a magnifying glass]
DIAGRAM RULES: the Bolivia arrow points down and the second stack is much smaller. In the basin sketch the inflow and the outflow
have the same width. The triangle has exactly three corners, with exactly two lit. No numbers other than those in the labels.
Use exactly the text above, spelled exactly; do not add any other words or numbers.

## Prompt K

CENTRE (large oval, dominant): "K. The Mundell-Fleming Model and Exchange Rate Crises" and below it, smaller: "Why do some
countries recover after a devaluation while others collapse?" Small sketch in the centre: a falling coin, and from it one path that
curves up to a busy factory and one path that goes down to a closed factory.
FOUR BRANCHES, curved and tapering, radiating from the centre, each ending in an oval with its title:
1. CYAN (#38bdf8) branch "Two markets at home" with offshoots:
   - "Goods market and money market" [a small axis diagram: one line falls from upper left to lower right, one line rises from lower left to upper right, one dot where they cross; no text on the axes]
   - "Fix the money or the interest rate" [a central banker with two levers, only one can be locked]
   - "A boom raises the interest rate: crowding out" [an upward arrow above a small factory that is pushed aside]
2. LAVENDER (#a78bfa) branch "The open economy" with offshoots:
   - "Free capital: the world sets the interest rate" [two lakes joined by a wide canal, water at the same level]
   - "Fixed rate: fiscal policy is strong" [a government building with a strong arm, a padlock on a coin]
   - "Flexible rate: monetary policy is strong" [a central bank with a strong arm, a coin on a spring]
3. EMERALD (#34d399) branch "Four crises" with offshoots:
   - "1. Reserves run out" [an open, empty vault]
   - "2. The government gives up" [a white flag on a government building]
   - "3. Lending stops" [a closed tap with the last drop]
   - "4. Debts in foreign money grow" [a person under a growing ball marked by coins only, no text]
4. AMBER (#fbbf24) branch "Five cases" with offshoots:
   - "Mexico and Chile, 1982" [an oil barrel and a copper ingot]
   - "Mexico, 1994" [a calendar page without text and a stack of bonds]
   - "East Asia, 1997" [a row of falling dominoes]
   - "Argentina, 2001" [a closed bank door with a queue of people]
   - "Bolivia, 2014 to 2026" [a gas pipeline and an almost empty jar of coins]
DIAGRAM RULES: in the axis diagram one line slopes down and one slopes up, and the dot lies exactly on both. The water in the two
lakes is level. The only flag is the plain white one. No numbers other than those in the labels, no text inside the sketches.
Use exactly the text above, spelled exactly; do not add any other words or numbers.
