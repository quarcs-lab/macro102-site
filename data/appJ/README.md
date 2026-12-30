# Data for Appendix J: Balance of Payments and Exchange Rates

Read by `notebooks/appJ-balance-of-payments-and-exchange-rates.ipynb` from
`https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appJ/` (from the branch of the draft until it is merged).

The World Bank series were read on December 30, 2026 from the World Bank API (World Development Indicators, updated
December 16, 2026) and rounded to three decimals of a billion U.S. dollars. `build_data.py` rebuilds `regimes_fx.csv` from the
data of Chapter 20 and checks the identities of the other files. It does not download anything.

## `reserves.csv`

International reserves at the end of the year, gold included: `iso3`, `country`, `year`, `reserves_bn` (billions of current U.S.
dollars). Series `FI.RES.TOTL.CD`, <https://data.worldbank.org/indicator/FI.RES.TOTL.CD>. Coverage: Argentina and Bolivia
1975–2025, Indonesia 1975–2004, Mexico 1976–2004, Malaysia, the Philippines, South Korea and Thailand 1989–2004, Brazil and Chile
only 1981.

## `mexico_1982.csv`

The balance of payments of Mexico in 1982, billions of current U.S. dollars: `order`, `account`, `item`, `value_bn`, `wdi_code`. The
financial account counts assets acquired minus liabilities incurred. Two items are differences of World Bank series:
services = goods and services minus goods, and other lending = financial account minus direct investment minus reserves and related
items. The World Bank has no capital account for that year. "Reserves and related items" (`BN.RES.INCL.CD`) also includes
credit from the International Monetary Fund and exceptional financing, so it is larger than the fall in the stock of reserves.

## `short_term_debt.csv`

Short-term foreign debt against reserves: `iso3`, `country`, `year`, `short_debt_bn`, `reserves_bn`, `debt_to_reserves` (percent),
`source`. 1981: World Bank, short-term external debt (`DT.DOD.DSTC.CD`) and reserves (`FI.RES.TOTL.CD`). 1996: Corsetti, Pesenti
and Roubini (1998), Bank of Italy discussion paper 343, Table 36, short-term debt to foreign banks (only the ratio). The two years use
different definitions of debt.

## `regimes_fx.csv`

Exchange rates at the end of the year, 1990–2025, for Bolivia, Ecuador, Hong Kong and Japan: `iso3`, `country`, `year`,
`per_usd` (national currency per U.S. dollar), `E` (its inverse, dollars per unit of national currency, the `E` of the book). From
`data/ch20/fx_crises.csv` (International Monetary Fund, Exchange Rates dataset). Ecuador adopted the dollar in 2000; from then on the
file keeps the conversion rate of 25,000 sucres per dollar
(<https://www.imf.org/external/np/sec/pr/2000/pr0032.htm>).
