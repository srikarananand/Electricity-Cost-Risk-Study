# Where Will the Electricity Budget Break?

**A state-level cost-risk study for multi-site operators.** Built on U.S. EIA retail electricity prices (2005–2025) and the EIA Short-Term Energy Outlook.

**Where this started:** the EIA research assistant. The idea came from my Research Analyst internship at the Hamm Institute for American Energy at Oklahoma State University (2025). I built the assistant as a course project for Agentic AI Systems at Oklahoma State (April 2026), then redesigned it from a chat assistant into this backtested cost-risk study.

**Read the report:** `docs/index.html` (static page with a portfolio calculator; no server needed).

**One-page decision memo for the CFO:** [`docs/decision-memo.md`](docs/decision-memo.md).

## The answer

Stop budgeting at last year's rate. Use EIA's regional outlook as the base case, hold at least 6.9% contingency everywhere and 14–30% in the five highest-risk states (HI, RI, DC, NV, CA), and focus site-level review on those states first.

## The business need

Multi-site operators (retail, restaurants, branch networks, healthcare) budget electricity one site at a time. The usual shortcuts are "carry last year's rate forward" or "add a flat 3%". Finance is rarely told which states are likely to break that assumption, by how much, or how much contingency to hold. This study turns public data into three decisions:

| Decision | Output |
|---|---|
| Which budgeting rule should we use? | Backtest of four rules, 51 states × 16 budget years (816 cases per rule) |
| Where is the budget most at risk? | State ranking by 90th-percentile overrun |
| What goes in the 2027 budget? | Base case from EIA's regional forecast, contingency from observed error, portfolio calculator |

## Key findings

- Carrying last year's rate forward under-budgets by about 4% on average and misses by more than 5% in 42% of state-years. A flat +3% escalator cuts that to 13%.
- Every rule fails in shock years: 2022–2023 produced the large overruns, with single-state misses up to 44%.
- A contingency of about 6.9% is a sound floor for most states. The highest-risk states (HI, RI, DC, NV, CA) need materially more.
- EIA's regional outlook disagrees with a flat 3% escalator: it is higher in the East North Central, Mid-Atlantic and South Atlantic divisions and lower in the Mountain division.

Full tables are in `outputs/`; the decision memo is in the report.

## Limits (read before using)

Commercial average price only (no tariffs, demand charges or hedges); consumption held constant; the STEO base case could not be scored against its own past vintages because the API serves only the latest one; 16 observations per state; division-level forecast applied to states. Details in `docs/METHODOLOGY.md`.

## Reproduce

```bash
pip install -r requirements.txt
python src/analysis.py        # backtest, 2027 base case, risk table -> outputs/
python src/build_report.py    # -> docs/index.html
pytest -q                     # checksum, arithmetic, no-lookahead tests
# optional refresh from EIA (EIA_API_KEY optional, DEMO_KEY is rate limited):
python src/pull_eia.py
```

## Repository layout

```
data/      EIA snapshots (checksum-tested)
src/       pull_eia.py, analysis.py, build_report.py, report_template.html
outputs/   scorecards, state backtest, 2027 budget and risk table
docs/      index.html (report), METHODOLOGY.md (KPIs, data dictionary, assumptions)
tests/     unit tests
archive/   the original AI chat-agent prototype (see below)
```

## What happened to the chat agent

The project began as a Streamlit chat agent for asking questions about EIA data. It was a good demo but a poor decision tool: answers varied between runs, nothing was backtested, and a finance team cannot take a chat transcript into a budget review. The data client from that prototype is preserved in `archive/agent/`; the analysis here replaced it with a fixed, tested, reproducible method.

Data: U.S. Energy Information Administration (public domain).
