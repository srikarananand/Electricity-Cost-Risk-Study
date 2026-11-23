"""Render docs/index.html (static report + calculator) from outputs/*.csv."""
import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
out = ROOT / "outputs"
res = json.load(open(out / "results.json"))
tab = pd.read_csv(out / "state_2027_budget_and_risk.csv")
bt = pd.read_csv(out / "backtest_state_year.csv")
score = pd.read_csv(out / "method_scorecard.csv")
yr = (bt[bt.method == "Flat +3%/yr escalator"].groupby("year").err
      .agg(["mean", "max"]).mul(100).round(1).reset_index())
data = {
    "states": tab[["state", "division", "price_2025", "base_2027", "flat3_2027", "steo_growth_%",
                   "p90_overrun", "worst", "overrun_freq", "contingency_%", "high_case_2027",
                   "spend_2025_$m"]].round(2).to_dict("records"),
    "score": score.round(2).to_dict("records"),
    "years": yr.to_dict("records"),
    "pooled": round(res["pooled_p90_flat3"], 1),
}
tmpl = (ROOT / "src/report_template.html").read_text()
html = tmpl.replace("/*__DATA__*/", "const D=" + json.dumps(data) + ";")
(ROOT / "docs").mkdir(exist_ok=True)
(ROOT / "docs/index.html").write_text(html)
print("wrote docs/index.html", len(html))
