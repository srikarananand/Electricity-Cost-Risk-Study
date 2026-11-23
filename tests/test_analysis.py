import hashlib, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import analysis as a

ROOT = Path(__file__).resolve().parents[1]

def test_snapshot_checksum():
    h = hashlib.sha256((ROOT / "data/commercial_electricity_by_state.csv").read_bytes()).hexdigest()
    assert h == "18f40b359a9676d5375aa8ab71347eadca9742573d2869a359ffd24d0dd170a1"

def test_all_states_mapped_once():
    assert len(a.STATE_DIV) == 51

def test_flat3_budget_arithmetic():
    price, _ = a.load()
    b = a.budgets(price, 2020, "TX")["Flat +3%/yr escalator"]
    assert abs(b - price["TX"][2018] * 1.03 ** 2) < 1e-9

def test_no_lookahead():
    price, _ = a.load()
    # budget for 2020 may only use <=2018
    p2 = price.copy(); p2.loc[2019:, "OH"] = 999
    assert a.budgets(p2, 2020, "OH") == a.budgets(price, 2020, "OH")
