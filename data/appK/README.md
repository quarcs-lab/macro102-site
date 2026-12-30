# Data for Appendix K: The Mundell-Fleming Model and Exchange Rate Crises

Read by `notebooks/appK-the-mundell-fleming-model-and-exchange-rate-crises.ipynb` from
`https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appK/` (from the branch of the draft until it is merged).
`build_data.py` rebuilds the three files from data that are already in this repository and from a few World Bank values written in
the script. It does not download anything.

## `crises.csv`

Yearly data of nine countries that had a currency crisis, 1979–2025: Argentina, Bolivia, Chile, Indonesia, Malaysia, Mexico, the
Philippines, South Korea and Thailand.

- `iso3`, `country`, `year`
- `reserves_bn`: international reserves at the end of the year, gold included, billions of current U.S. dollars. World Bank, World
  Development Indicators, <https://data.worldbank.org/indicator/FI.RES.TOTL.CD>, read on December 30, 2026 (updated December 16,
  2026). Only the years around each crisis are filled: Argentina and Bolivia 1979–2025, Chile 1979–1992, Indonesia and Mexico
  1979–2004, Malaysia, the Philippines, South Korea and Thailand 1989–2004.
- `ca_gdp`: current account, percent of GDP, from 1980. International Monetary Fund, World Economic Outlook
  (`data/ch20/current_account_imf.csv`).
- `growth`: growth of real GDP, percent. Global Macro Database (Müller, Xu, Lehbib and Chen, 2025;
  `data/snapshots/gmd_snapshots.csv`, actual values only).
- `balance_gdp`: budget balance of the government, percent of GDP; a deficit is negative. Global Macro Database.
- `per_usd`: national currency per U.S. dollar, average of the year, in the currency of today. Global Macro Database.
- `E`: its inverse, U.S. dollars per unit of national currency, the `E` of the book.

## `short_term_debt.csv`

Short-term foreign debt in percent of reserves at the end of the year before a crisis: `iso3`, `year`, `debt_to_reserves`, `source`.

- Mexico 1981 and 1993, Argentina 2000, Bolivia 2025: World Bank, short-term external debt (`DT.DOD.DSTC.CD`) and reserves
  (`FI.RES.TOTL.CD`), read on December 30, 2026.
- Thailand, South Korea, Indonesia, Malaysia and the Philippines 1996: Corsetti, Pesenti and Roubini (1998), Bank of Italy
  discussion paper 343, Table 36, short-term debt to foreign banks.
- The World Bank has no short-term debt of Chile for 1981.

## `bolivia_rate.csv`

The official exchange rate of Bolivia, average of the month, January 2010 to October 2026: `date`, `per_usd` (bolivianos per U.S.
dollar), `E` (dollars per boliviano). International Monetary Fund, Exchange Rates dataset (`data/ch20/bolivia.csv`). There is no
parallel rate in the file, because we found no reliable monthly series.
