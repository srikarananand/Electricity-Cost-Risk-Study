"""Backtest budget methods for commercial electricity cost and build the 2027 base case.

Inputs : data/commercial_electricity_by_state.csv  (EIA retail-sales, annual)
         data/steo_commercial_price_by_division.csv (EIA STEO, annual)
Outputs: outputs/*.csv and outputs/results.json
Horizon: budget for year Y is set using actuals through Y-2 (a 2027 budget is
         built in late 2026 when 2025 is the last complete year).
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DIV = {
 "NEW": "CT ME MA NH RI VT", "MAT": "NY NJ PA", "ENC": "IL IN MI OH WI",
 "WNC": "IA KS MN MO NE ND SD", "SAT": "DE DC FL GA MD NC SC VA WV",
 "ESC": "AL KY MS TN", "WSC": "AR LA OK TX", "MTN": "AZ CO ID MT NV NM UT WY",
 "PAC": "AK CA HI OR WA"}
STATE_DIV = {s: d for d, v in DIV.items() for s in v.split()}
H = 2
TEST_YEARS = range(2010, 2026)


def load():
    df = pd.read_csv(ROOT / "data/commercial_electricity_by_state.csv",
                     names=["geo", "year", "price", "sales_mkwh"])
    price = df.pivot(index="year", columns="geo", values="price")
    sales = df.pivot(index="year", columns="geo", values="sales_mkwh")
    return price, sales


def budgets(price, y, state):
    p = price[state]
    us = price["US"]
    base = p[y - H]
    g3 = (p[y - H] / p[y - H - 3]) ** (1 / 3) - 1
    gus = (us[y - H] / us[y - H - 3]) ** (1 / 3) - 1
    return {
        "Hold last actual": base,
        "Flat +3%/yr escalator": base * 1.03 ** H,
        "National 3-yr trend": base * (1 + gus) ** H,
        "State 3-yr trend": base * (1 + g3) ** H,
    }


def backtest(price):
    rows = []
    for st in STATE_DIV:
        for y in TEST_YEARS:
            actual = price[st][y]
            for m, b in budgets(price, y, st).items():
                rows.append((st, y, m, b, actual, (actual - b) / b))
    return pd.DataFrame(rows, columns=["state", "year", "method", "budget", "actual", "err"])


def summarize(bt):
    def f(g):
        return pd.Series({
            "MAPE_%": g.err.abs().mean() * 100,
            "bias_%": g.err.mean() * 100,
            "overrun_gt5_%_of_cases": (g.err > 0.05).mean() * 100,
            "P90_overrun_%": g.err.quantile(0.9) * 100,
            "worst_overrun_%": g.err.max() * 100,
        })
    return bt.groupby("method").apply(f, include_groups=False).round(2)


def main():
    price, sales = load()
    out = ROOT / "outputs"; out.mkdir(exist_ok=True)
    bt = backtest(price)
    bt.to_csv(out / "backtest_state_year.csv", index=False)
    summ = summarize(bt)
    summ.to_csv(out / "method_scorecard.csv")
    calm = summarize(bt[~bt.year.isin([2021, 2022, 2023])])
    calm.to_csv(out / "method_scorecard_ex_2021_23.csv")

    # per-state risk under the flat +3% escalator (the common FP&A default)
    base = bt[bt.method == "Flat +3%/yr escalator"]
    st = base.groupby("state").err.agg(
        mean_err=lambda s: s.mean() * 100,
        p90_overrun=lambda s: s.quantile(0.9) * 100,
        worst=lambda s: s.max() * 100,
        overrun_freq=lambda s: (s > 0.05).mean() * 100).round(2)

    # 2027 base case: state 2025 price scaled by STEO division growth 2025->2027
    steo = pd.read_csv(ROOT / "data/steo_commercial_price_by_division.csv")
    sp = steo.pivot(index="year", columns="division", values="price_cents_per_kwh")
    rows = []
    for s, d in STATE_DIV.items():
        g = sp[d][2027] / sp[d][2025]
        p25 = price[s][2025]
        rows.append((s, d, p25, p25 * g, (g - 1) * 100,
                     p25 * 1.03 ** 2, sales[s][2025]))
    fc = pd.DataFrame(rows, columns=["state", "division", "price_2025", "base_2027",
                                     "steo_growth_%", "flat3_2027", "sales_2025_mkwh"]).set_index("state")
    fc["spend_2025_$m"] = fc.price_2025 / 100 * fc.sales_2025_mkwh
    fc["gap_vs_flat3_%"] = (fc.base_2027 / fc.flat3_2027 - 1) * 100
    tab = fc.join(st)
    pooled_p90 = float(base.err.quantile(0.9) * 100)
    # state P90 rests on 16 observations, so it is floored at the pooled 51-state P90
    tab["contingency_%"] = tab.p90_overrun.clip(lower=pooled_p90).round(2)
    tab["high_case_2027"] = tab.base_2027 * (1 + tab["contingency_%"] / 100)
    tab = tab.round(3).sort_values("p90_overrun", ascending=False)
    tab.to_csv(out / "state_2027_budget_and_risk.csv")

    json.dump({"scorecard": summ.to_dict("index"), "scorecard_ex_2021_23": calm.to_dict("index"),
               "pooled_p90_flat3": pooled_p90, "n_states": len(STATE_DIV), "n_cases": int(len(bt) / 4)},
              open(out / "results.json", "w"), indent=1)
    pd.set_option("display.width", 200)
    print(summ); print(calm); print(tab.head(12)); print(tab.tail(6))


if __name__ == "__main__":
    main()
