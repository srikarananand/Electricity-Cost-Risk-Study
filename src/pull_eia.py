"""Refresh the data snapshots from the EIA API v2.

Usage: EIA_API_KEY=... python src/pull_eia.py   (falls back to DEMO_KEY, which is rate limited)
Writes data/commercial_electricity_by_state.csv (no header: geo,year,price_c_per_kwh,sales_million_kwh)
and data/steo_commercial_price_by_division.csv. Re-run src/analysis.py and src/build_report.py afterwards.
The checksum test in tests/ will fail after a refresh by design: update the expected hash deliberately.
"""
import os
import csv
from pathlib import Path
import requests

BASE = "https://api.eia.gov/v2"
KEY = os.environ.get("EIA_API_KEY", "DEMO_KEY")
DATA = Path(__file__).resolve().parents[1] / "data"
DIV_SERIES = {"NEW": "NEC", "MAT": "MAC", "ENC": "ENC", "WNC": "WNC", "SAT": "SAC",
              "ESC": "ESC", "WSC": "WSC", "MTN": "MTN", "PAC": "PAC", "US": "US"}


def get(route, params):
    rows, offset = [], 0
    while True:
        p = {"api_key": KEY, "length": 5000, "offset": offset, **params}
        r = requests.get(f"{BASE}/{route}/data/", params=p, timeout=60)
        r.raise_for_status()
        page = r.json()["response"]["data"]
        rows += page
        if len(page) < 5000:
            return rows
        offset += 5000


def pull_retail():
    rows = get("electricity/retail-sales", {
        "frequency": "annual", "data[0]": "price", "data[1]": "sales",
        "facets[sectorid][]": "COM", "start": 2005, "end": 2025,
        "sort[0][column]": "period", "sort[0][direction]": "asc"})
    out = sorted((int(r["period"]), r["stateid"], r["price"], r["sales"]) for r in rows if r["price"])
    with open(DATA / "commercial_electricity_by_state.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        for y, s, p, q in out:
            w.writerow([s, y, round(float(p), 2), round(float(q))])


def pull_steo():
    ids = [f"ESCMU_{v}" for v in DIV_SERIES.values()]
    params = {"frequency": "annual", "data[0]": "value", "start": 2023, "end": 2027,
              "facets[seriesId][]": ids}
    rows = get("steo", params)
    inv = {f"ESCMU_{v}": k for k, v in DIV_SERIES.items()}
    with open(DATA / "steo_commercial_price_by_division.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["series_id", "division", "year", "price_cents_per_kwh"])
        for r in sorted(rows, key=lambda r: (r["seriesId"], r["period"])):
            w.writerow([r["seriesId"], inv[r["seriesId"]], r["period"], r["value"]])


if __name__ == "__main__":
    pull_retail()
    pull_steo()
