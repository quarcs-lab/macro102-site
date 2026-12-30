# Data for Appendix K: The Mundell-Fleming Model and Exchange Rate Crises

Read by `notebooks/appK-the-mundell-fleming-model-and-exchange-rate-crises.ipynb` from
`https://raw.githubusercontent.com/quarcs-lab/macro102-site/main/data/appK/` (from the branch of the draft until it is merged).
`build_data.py` rebuilds the other three files from `world_bank.csv`, from data that are already in this repository, and from a few
World Bank values of short-term debt written in the script. It does not download anything.

## `world_bank.csv`

World Bank, World Development Indicators (updated December 16, 2026), read from the API on December 30, 2026: `iso3`, `country`,
`year`, `reserves_bn`, `with_gold_bn`, `ca_gdp`.

- `reserves_bn`: reserves at the end of the year without gold, billions of current U.S. dollars,
  <https://data.worldbank.org/indicator/FI.RES.XGLD.CD>.
- `with_gold_bn`: reserves with gold at the London price of December 31, billions of current U.S. dollars,
  <https://data.worldbank.org/indicator/FI.RES.TOTL.CD>. Bolivia in 2025 is from its central bank, and Chile from 1983 to 1985 is
  empty. The reasons are in `data/appJ/README.md`.
- `ca_gdp`: current account, percent of GDP, <https://data.worldbank.org/indicator/BN.CAB.XOKA.GD.ZS>.

## `crises.csv`

Yearly data of nine countries that had a currency crisis, 1979–2025: Argentina, Bolivia, Chile, Indonesia, Malaysia, Mexico, the
Philippines, South Korea and Thailand.

- `iso3`, `country`, `year`
- `reserves_bn`, `with_gold_bn` and `ca_gdp`: from `world_bank.csv`. Reserves are filled only around each crisis: Argentina and Bolivia 1979–2025,
  Chile 1979–1992, Indonesia and Mexico 1979–2004, Malaysia, the Philippines, South Korea and Thailand 1984–2004.
- An earlier version took the current account from the World Economic Outlook. For Mexico before 1995 that series differs from the
  balance of payments (−0.8 percent of GDP in 1982, against −3.2 here), so this version uses one source for all countries.
- `growth`: growth of real GDP, percent. Global Macro Database (Müller, Xu, Lehbib and Chen, 2025;
  `data/snapshots/gmd_snapshots.csv`, actual values only).
- `balance_gdp`: budget balance of the government, percent of GDP; a deficit is negative. Global Macro Database. The series does not
  cover the same parts of the state in every country and year, and other sources differ by one to four points (Bolivia 2025: 11.6
  here, 11.4 in the World Economic Outlook, 12.2 in Hausmann and others 2026).
- `per_usd`: national currency per U.S. dollar, average of the year, in the currency of today. Global Macro Database.
- `E`: its inverse, U.S. dollars per unit of national currency, the `E` of the book.

## `short_term_debt.csv`

Short-term foreign debt in percent of reserves at the end of the year before a crisis: `iso3`, `year`,
`debt_to_reserves` (without gold), `debt_to_with_gold`, `source`.

- Mexico 1981 and 1993, Argentina 2000, Bolivia 2025: World Bank, short-term external debt (`DT.DOD.DSTC.CD`) and reserves
  without and with gold (`FI.RES.XGLD.CD`, `FI.RES.TOTL.CD`), read on December 30, 2026.
- Thailand, South Korea, Indonesia, Malaysia and the Philippines 1996: Corsetti, Pesenti and Roubini (1998), Bank of Italy
  discussion paper 343, Table 36, short-term debt to foreign banks. The ratio with gold is our calculation (see `data/appJ/README.md`). This definition is narrower than the one
  of the World Bank, so the two groups should not be compared by size.
- The World Bank has no short-term debt of Chile for 1981.

## `bolivia_rate.csv`

The official exchange rate of Bolivia, average of the month, January 2010 to October 2026: `date`, `per_usd` (bolivianos per U.S.
dollar), `E` (dollars per boliviano). Until May 2026 the file has the middle of the buying and
selling rates, 6.91; the selling rate was 6.96. The value of February 2026 (7.006) differs from the official quote. International Monetary Fund, Exchange Rates dataset (`data/ch20/bolivia.csv`). There is no
parallel rate in the file, because we found no reliable monthly series.
