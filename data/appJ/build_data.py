"""Data of Appendix J. Rebuilds reserves.csv, short_term_debt.csv and regimes_fx.csv, and checks the identities.

usage: python build_data.py      (run it anywhere; it finds the files next to itself)

The World Bank series (../appK/world_bank.csv, mexico_1982.csv and the debts below) were read from the World Bank
API on December 30, 2026 (see README.md); this script does not download them again.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = {"BOL": "Bolivia", "ECU": "Ecuador", "HKG": "Hong Kong", "JPN": "Japan"}
# Short-term foreign debt at the end of 1981, billions of dollars (World Bank, DT.DOD.DSTC.CD)
DEBT_1981 = [("MEX", 24.983), ("ARG", 12.921), ("BRA", 15.352), ("BOL", 0.303)]
# Short-term debt to foreign banks at the end of 1996, percent of reserves (Corsetti, Pesenti and Roubini 1998, Table 36)
DEBT_1996 = [("KOR", 213), ("IDN", 181), ("THA", 169), ("PHL", 77), ("MYS", 47)]
SUCRES = 25000.0                                   # sucres per dollar when Ecuador adopted the dollar in 2000


def read(path):
    with open(os.path.join(HERE, path), newline="") as f:
        return list(csv.DictReader(f))


def reserves_and_debt():
    bank = [r for r in read("../appK/world_bank.csv") if r["reserves_bn"]]
    names = {r["iso3"]: r["country"] for r in bank}
    with open(os.path.join(HERE, "reserves.csv"), "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["iso3", "country", "year", "reserves_bn", "with_gold_bn"])
        out.writerows([r[c] for c in ("iso3", "country", "year", "reserves_bn", "with_gold_bn")] for r in bank)
    # Reserves without gold, and with gold
    stock = {(r["iso3"], r["year"]): (float(r["reserves_bn"]), float(r["with_gold_bn"])) for r in bank if r["with_gold_bn"]}
    with open(os.path.join(HERE, "short_term_debt.csv"), "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["iso3", "country", "year", "short_debt_bn", "reserves_bn", "with_gold_bn", "debt_to_reserves",
                      "debt_to_with_gold", "source"])
        for iso3, bn in DEBT_1981:
            held, with_gold = stock[iso3, "1981"]
            out.writerow([iso3, names[iso3], 1981, bn, held, with_gold, round(100 * bn / held, 1),
                          round(100 * bn / with_gold, 1), "World Bank WDI"])
        for iso3, ratio in DEBT_1996:
            held, with_gold = stock[iso3, "1996"]                       # the paper gives only the ratio without gold
            out.writerow([iso3, names[iso3], 1996, "", held, with_gold, ratio, round(ratio * held / with_gold, 1),
                          "Corsetti, Pesenti and Roubini (1998), Table 36"])
    print(f"reserves.csv: {len(bank)} rows")


def regimes():
    rows = [r for r in read("../ch20/fx_crises.csv") if r["iso3"] in NAMES]
    rows.sort(key=lambda r: (r["iso3"], int(r["year"])))
    with open(os.path.join(HERE, "regimes_fx.csv"), "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["iso3", "country", "year", "per_usd", "E"])
        for r in rows:
            rate = float(r["per_usd_eop"])
            if r["iso3"] == "ECU" and int(r["year"]) >= 2000:
                rate = SUCRES
            out.writerow([r["iso3"], NAMES[r["iso3"]], r["year"], rate, f"{1 / rate:.6g}"])
    print(f"regimes_fx.csv: {len(rows)} rows")


def checks():
    m = {r["item"]: float(r["value_bn"]) for r in read("mexico_1982.csv")}
    account = {r["item"]: r["account"] for r in read("mexico_1982.csv")}
    ca = sum(v for k, v in m.items() if account[k] == "Current account")
    fa = sum(v for k, v in m.items() if account[k] == "Financial account")
    assert abs(ca + 5.889) < 0.002 and abs(fa + 13.342) < 0.002          # World Bank totals
    assert abs(ca + m["Errors and omissions"] - fa) < 0.002              # CA + EO = FA
    stock = {(r["iso3"], r["year"]): float(r["reserves_bn"]) for r in read("reserves.csv")}
    for r in read("short_term_debt.csv"):
        if r["short_debt_bn"]:
            assert abs(stock[r["iso3"], r["year"]] - float(r["reserves_bn"])) < 0.001
            assert abs(100 * float(r["short_debt_bn"]) / float(r["reserves_bn"]) - float(r["debt_to_reserves"])) < 0.1
            assert abs(100 * float(r["short_debt_bn"]) / float(r["with_gold_bn"]) - float(r["debt_to_with_gold"])) < 0.1
    print("mexico_1982.csv and short_term_debt.csv: identities hold")


if __name__ == "__main__":
    reserves_and_debt()
    regimes()
    checks()
