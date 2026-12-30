"""Data of Appendix K, from files that are already in this repository.

usage: python build_data.py      (run it anywhere; it finds the files next to itself)

world_bank.csv holds the World Bank series, read from its API on December 30, 2026 (see README.md).
"""
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
COUNTRIES = ["ARG", "BOL", "CHL", "IDN", "KOR", "MEX", "MYS", "PHL", "THA"]
FIRST, LAST = 1979, 2025

# Short-term foreign debt in percent of reserves at the end of the year before the crisis. The World Bank gives the
# debt in dollars (DT.DOD.DSTC.CD); for East Asia the ratio is in Corsetti, Pesenti and Roubini (1998), Table 36.
# Both measures are kept: reserves_bn does not include gold, with_gold_bn does.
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
    bank = read("world_bank.csv").set_index(["iso3", "year"])
    table = table.join(bank[["reserves_bn", "with_gold_bn", "ca_gdp"]]).reset_index()
    table["country"] = table["iso3"].map(names)
    table["E"] = (1 / table["USDfx"]).map(lambda x: float(f"{x:.5g}"))
    table = table.rename(columns={"govdef_GDP": "balance_gdp", "USDfx": "per_usd"})
    for column in ["growth", "balance_gdp", "ca_gdp"]:
        table[column] = table[column].round(1)
    columns = ["iso3", "country", "year", "reserves_bn", "with_gold_bn", "ca_gdp", "growth", "balance_gdp", "per_usd", "E"]
    table[columns].sort_values(["iso3", "year"]).to_csv(os.path.join(HERE, "crises.csv"), index=False)
    print("crises.csv:", len(table), "rows")
    return bank


def debt(bank):
    old = read("../appJ/short_term_debt.csv").set_index(["iso3", "year"])
    measures = {"debt_to_reserves": "reserves_bn", "debt_to_with_gold": "with_gold_bn"}
    rows = [[i, y] + [round(old.loc[(i, y), m], 0) for m in measures] + [old.loc[(i, y), "source"]] for i, y in APPJ]
    for (i, y), bn in WORLD_BANK_DEBT.items():
        ratios = [round(100 * bn / bank.loc[(i, y), column], 0) for column in measures.values()]
        rows.append([i, y] + ratios + ["World Bank WDI"])
    out = pd.DataFrame(rows, columns=["iso3", "year", *measures, "source"]).sort_values(["iso3", "year"])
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
