# GMD Snapshots data

The data behind the book's interactive [GMD Snapshots](https://quarcs-lab.github.io/macro102-site/apps/gmd-snapshots.html) page, from the [Global Macro Database](https://www.globalmacrodata.com) (Müller, Xu, Lehbib and Chen 2025), release 2026_09 (September 30, 2026), built by the `/write-gmd-snapshots` skill. Generated: do not edit by hand.

The Global Macro Database is free for academic and teaching use under its [Research Use Terms](https://www.globalmacrodata.com/license.html). Cite it as: Müller, K., Xu, C., Lehbib, M., & Chen, Z. (2025). *The Global Macro Database: A New International Macroeconomic Dataset*. NBER Working Paper 33714. For your own work, get the latest data from [globalmacrodata.com](https://www.globalmacrodata.com) or with its Python package (`pip install global_macro_data`), as the page's code does.

`gmd_snapshots.csv` has one row per country, year and variable (1210-2031). Values are rounded to 6 significant digits. Missing values have no row.

| Column | Definition |
|---|---|
| `iso3` | three-letter country code (the GMD's `ISO3`) |
| `country` | country name (the GMD's `countryname`) |
| `year` | year |
| `variable` | the variable (see the table below) |
| `value` | its value |
| `status` | "actual" or "GMD projection" (the years after last_actual) |
| `last_actual` | the last year with an actual (not projected) value of this country and variable |

| Variable | Definition (GMD series) | Unit |
|---|---|---|
| `rGDP_pc_USD` | Real GDP per capita (`rGDP_pc_USD`) | US dollars of 2015 per person |
| `growth` | Real GDP growth (yearly percent change of `rGDP`) | percent per year |
| `infl` | Inflation (`infl`) | percent per year (consumer prices) |
| `unemp` | Unemployment rate (`unemp`) | percent of the labor force |
| `cbrate` | Policy rate (`cbrate`) | percent per year |
| `strate` | Short-term rate (`strate`) | percent per year |
| `ltrate` | Long-term rate (`ltrate`) | percent per year |
| `M0_growth` | Monetary base (M0) (yearly percent change of `M0`) | percent per year |
| `M2_growth` | Broad money (M2) (yearly percent change of `M2`) | percent per year |
| `USDfx` | Local currency per US dollar (`USDfx`) | units of today's local currency per US dollar |
| `REER` | Real effective exchange rate (`REER`) | index (2015 = 100) |
| `hcons_GDP` | Household consumption (`hcons_GDP`) | % of GDP |
| `inv_GDP` | Investment (`inv_GDP`) | % of GDP |
| `gcons_GDP` | Government consumption (`gcons_GDP`) | % of GDP |
| `exports_GDP` | Exports (`exports_GDP`) | % of GDP |
| `imports_GDP` | Imports (`imports_GDP`) | % of GDP |
| `CA_GDP` | Current account (`CA_GDP`) | % of GDP |
| `govrev_GDP` | Revenue (`govrev_GDP`) | % of GDP |
| `govtax_GDP` | Tax revenue (`govtax_GDP`) | % of GDP |
| `govexp_GDP` | Spending (`govexp_GDP`) | % of GDP |
| `govdef_GDP` | Budget balance (`govdef_GDP`) | % of GDP (a deficit is negative) |
| `govdebt_GDP` | Government debt (`govdebt_GDP`) | % of GDP |
| `rHPI` | Real house prices (`rHPI`) | index (2015 = 100), adjusted for inflation |
| `GDP_USD_bn` | GDP (`nGDP_USD` / 1000) | billions of US dollars (current prices) |
| `pop` | Population (`pop`) | millions of people |

The GMD flags each projected value (`forecast_<code>` = 1; a percent change is projected when its year's level is). `last_actual` is the last year with an actual value, and every later year has status "GMD projection".
