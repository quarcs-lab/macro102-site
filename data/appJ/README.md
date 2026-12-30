# Data for Appendix J: Balance of Payments and Exchange Rates

Read by `notebooks/appJ-balance-of-payments-and-exchange-rates.ipynb` from
`https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appJ/` (from the branch of the draft until it is merged).

The World Bank series were read on December 30, 2026 from the World Bank API (World Development Indicators, updated
December 16, 2026) and rounded to three decimals of a billion U.S. dollars. `build_data.py` rebuilds `regimes_fx.csv` from the
data of Chapter 20 and checks the identities of the other files. It does not download anything.

## `reserves.csv`

International reserves at the end of the year, billions of current U.S. dollars, in two measures: `iso3`, `country`, `year`,
`reserves_bn`, `with_gold_bn`.

- `reserves_bn`: without gold, series `FI.RES.XGLD.CD`, <https://data.worldbank.org/indicator/FI.RES.XGLD.CD>.
- `with_gold_bn`: with gold, series `FI.RES.TOTL.CD`, <https://data.worldbank.org/indicator/FI.RES.TOTL.CD>. Gold is valued at the
  London price of December 31, so this measure can change when the bank buys and sells nothing.

Coverage: Argentina and Bolivia
1979–2025, Chile 1979–1992, Indonesia and Mexico 1979–2004, Malaysia, the Philippines, South Korea and Thailand 1984–2004, Brazil
only 1981. Two gaps in the World Bank series with gold:

- Bolivia in 2025. The series shows 0.580 billion, the same number as the series without gold, so the gold is missing. The file has
  3.713 billion, the total of the Central Bank of Bolivia (press release 5 of 2026). For 2024 the two sources agree (1.977).
- Chile in 1983, 1984 and 1985. Both series show the same number, and the gold is missing. `with_gold_bn` is empty in these years.

The published numbers are gross. For Thailand in 1997 they do not subtract 23.4 billion dollars of forward contracts.

## `mexico_1982.csv`

The balance of payments of Mexico in 1982, billions of current U.S. dollars: `order`, `account`, `item`, `value_bn`, `wdi_code`. The
financial account counts assets acquired minus liabilities incurred. Two items are differences of World Bank series:
services = goods and services minus goods, and other borrowing or lending, net = financial account minus direct investment minus reserves and related
items. The World Bank has no capital account for that year. "Reserves and related items" (`BN.RES.INCL.CD`) also includes
credit from the International Monetary Fund and exceptional financing, so it is larger than the fall in the stock of reserves.

## `short_term_debt.csv`

Short-term foreign debt against reserves: `iso3`, `country`, `year`, `short_debt_bn`, `reserves_bn`, `with_gold_bn`, `debt_to_reserves` and
`debt_to_with_gold` (percent of reserves without and with gold), `source`. The two years use different definitions of debt.

- 1981: World Bank, short-term external debt (`DT.DOD.DSTC.CD`) and the two measures of reserves.
- 1996: Corsetti, Pesenti and Roubini (1998), Bank of Italy discussion paper 343, Table 36, short-term debt to foreign banks. The
  paper gives only one ratio, and the part of it that we could read does not define reserves. We read the ratio as one without gold, because the
  companion paper of the same authors ("Paper tigers?", June 1998, appendix 2) uses line 1l.d of the International Financial
  Statistics, total reserves minus gold. `debt_to_with_gold` is our calculation: the ratio times reserves without gold, divided by
  reserves with gold. With the opposite reading no country would change sides of 100 percent.

## `regimes_fx.csv`

Exchange rates at the end of the year, 1990–2025, for Bolivia, Ecuador, Hong Kong and Japan: `iso3`, `country`, `year`,
`per_usd` (national currency per U.S. dollar), `E` (its inverse, dollars per unit of national currency, the `E` of the book). From
`data/ch20/fx_crises.csv` (International Monetary Fund, Exchange Rates dataset). Ecuador adopted the dollar in 2000; from then on the
file keeps the conversion rate of 25,000 sucres per dollar
(<https://www.imf.org/external/np/sec/pr/2000/pr0032.htm>).
