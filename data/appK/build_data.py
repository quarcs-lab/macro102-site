"""Data of Appendix K, from files that are already in this repository and a few World Bank values.

usage: python build_data.py      (run it anywhere; it finds the files next to itself)

The World Bank values below were read from the World Bank API on December 30, 2026 (see README.md).
"""
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
COUNTRIES = ["ARG", "BOL", "CHL", "IDN", "KOR", "MEX", "MYS", "PHL", "THA"]
FIRST, LAST = 1979, 2025

# Reserves of Chile, gold included, billions of current U.S. dollars, 1979-1992 (FI.RES.TOTL.CD)
CHILE = [2.719, 4.128, 3.890, 2.597, 2.036, 2.303, 2.450, 3.053, 3.381, 3.909, 4.331, 6.784, 7.700, 9.790]

# Short-term foreign debt in percent of reserves at the end of the year before the crisis. The World Bank gives the
# debt in dollars (DT.DOD.DSTC.CD); for East Asia the ratio is in Corsetti, Pesenti and Roubini (1998), Table 36.
WORLD_BANK_DEBT = {("MEX", 1993): 36.257, ("ARG", 2000): 28.325, ("BOL", 2025): 0.761}
APPJ = [("MEX", 1981), ("THA", 1996), ("KOR", 1996), ("IDN", 1996), ("MYS", 1996), ("PHL", 1996)]


def read(path):
    return pd.read_csv(os.path.join(HERE, path), low_memory=False)


def crises():
    gmd = read("../snapshots/gmd_snapshots.csv")
    gmd = gmd[gmd["iso3"].isin(COUNTRIES) & gmd["year"].between(FIRST, LAST) & (gmd["status"] == "actual")]
    names = gmd.drop_duplicates("iso3").set_index("iso3")["country"]
    table = gmd[gmd["variable"].isin(["growth", "govdef_GDP", "USDfx"])]
    table = table.pivot(index=["iso3", "year"], columns="variable", values="value")
    ca = read("../ch20/current_account_imf.csv").set_index(["iso3", "year"])["ca_gdp"]
    reserves = read("../appJ/reserves.csv").set_index(["iso3", "year"])["reserves_bn"]
    chile = pd.Series(CHILE, index=[("CHL", 1979 + i) for i in range(len(CHILE))])
    reserves = pd.concat([reserves.drop(("CHL", 1981)), chile])
    reserves.index = pd.MultiIndex.from_tuples(reserves.index, names=["iso3", "year"])
    table = table.join(ca).join(reserves.rename("reserves_bn")).reset_index()
    table["country"] = table["iso3"].map(names)
    table["E"] = (1 / table["USDfx"]).map(lambda x: float(f"{x:.5g}"))
    table = table.rename(columns={"govdef_GDP": "balance_gdp", "USDfx": "per_usd"})
    for column in ["growth", "balance_gdp", "ca_gdp"]:
        table[column] = table[column].round(1)
    columns = ["iso3", "country", "year", "reserves_bn", "ca_gdp", "growth", "balance_gdp", "per_usd", "E"]
    table[columns].sort_values(["iso3", "year"]).to_csv(os.path.join(HERE, "crises.csv"), index=False)
    print("crises.csv:", len(table), "rows")
    return reserves


def debt(reserves):
    old = read("../appJ/short_term_debt.csv").set_index(["iso3", "year"])
    rows = [[i, y, round(old.loc[(i, y), "debt_to_reserves"], 0), old.loc[(i, y), "source"]] for i, y in APPJ]
    for (i, y), bn in WORLD_BANK_DEBT.items():
        rows.append([i, y, round(100 * bn / reserves[(i, y)], 0), "World Bank, DT.DOD.DSTC.CD and FI.RES.TOTL.CD"])
    out = pd.DataFrame(rows, columns=["iso3", "year", "debt_to_reserves", "source"]).sort_values(["iso3", "year"])
    out.to_csv(os.path.join(HERE, "short_term_debt.csv"), index=False)
    print(out.to_string())


def bolivia():
    b = read("../ch20/bolivia.csv")
    b = b[(b["series"] == "fx_monthly") & (b["date"] >= "2010-01")].copy()
    b["per_usd"], b["E"] = b["value"], (1 / b["value"]).round(5)
    b[["date", "per_usd", "E"]].to_csv(os.path.join(HERE, "bolivia_rate.csv"), index=False)
    print("bolivia_rate.csv:", len(b), "rows, to", b["date"].max())


if __name__ == "__main__":
    debt(crises())
    bolivia()
