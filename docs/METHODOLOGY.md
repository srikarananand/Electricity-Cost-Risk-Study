# Methodology, KPI definitions and data dictionary

## Question and design

Can a multi-site operator set a better electricity budget, and size contingency, using public data? For a budget year Y, the budget is set with actuals through Y−2 (a 2027 budget is built in late 2026, when 2025 is the last complete year). Each rule is scored against the actual commercial price in Y for every state and every Y from 2010 to 2025.

## Budgeting rules

| Rule | Budget price for year Y |
|---|---|
| Hold last actual | P(Y−2) |
| Flat +3%/yr escalator | P(Y−2) × 1.03² |
| National 3-yr trend | P(Y−2) × (1 + g_US)², g_US = 3-year CAGR of the U.S. price ending Y−2 |
| State 3-yr trend | P(Y−2) × (1 + g_state)², same on the state's own price |

## KPI definitions

- **Error** = (actual − budget) / budget. Positive = overrun (under-budgeted).
- **MAPE** = mean of |error|.
- **Bias** = mean of error. Positive means the rule under-budgets on average.
- **Overrun >5%** = share of state-years with error above +5%.
- **P90 overrun** = 90th percentile of error. One in ten cases was worse.
- **Worst miss** = maximum error.
- **Contingency %** = max(state P90 overrun under the flat escalator, pooled 51-state P90). The floor exists because one state has only 16 observations.
- **2027 base** = state 2025 actual × STEO division price in 2027 ÷ STEO division price in 2025.
- **2027 high case** = base × (1 + contingency %).
- **STEO vs flat 3%** = base ÷ (2025 price × 1.03²) − 1.

## Data dictionary

`data/commercial_electricity_by_state.csv` (no header)

| Column | Meaning |
|---|---|
| 1 geo | State code, DC, census division (NEW, MAT, ENC, WNC, SAT, ESC, WSC, MTN, PACC, PACN) or US |
| 2 year | Calendar year |
| 3 price | Average commercial retail price, cents per kWh |
| 4 sales | Commercial sales, million kWh (rounded) |

`data/steo_commercial_price_by_division.csv`: `series_id` (EIA STEO `ESCMU_*`), `division`, `year`, `price_cents_per_kwh`. Divisions: NEW New England, MAT Mid-Atlantic, ENC East North Central, WNC West North Central, SAT South Atlantic, ESC East South Central, WSC West South Central, MTN Mountain, PAC Pacific, US national. Values for 2023–2025 are estimated actuals and 2026–2027 are forecasts; the snapshot reflects the STEO vintage available when it was pulled.

State-to-division mapping follows the Census divisions and is defined in `src/analysis.py`.

## Assumptions and limits

1. Commercial-sector average price stands in for a site's rate; tariffs, demand charges, taxes and contracts are not modeled.
2. Consumption is constant; volume variance is out of scope.
3. The STEO base case is not backtested (only the latest vintage is available from the API). The contingency is measured on the flat-escalator rule and applied to the STEO base case as an assumption.
4. Each state inherits its division's STEO growth. Pacific is a blunt fit for Hawaii and Alaska.
5. 2010–2025 includes the 2022–2023 price shock; excluding 2021–2023, the flat escalator's P90 overrun falls from 6.9% to 4.4% (`outputs/method_scorecard_ex_2021_23.csv`). The contingency floor therefore depends on whether a shock year is considered likely in the budget horizon.
6. The calculator sums site-level contingency, which assumes states miss together.

## Verification

`pytest` checks the data checksum, the escalator arithmetic, the state-to-division map and that budgets use no data after Y−2.
